"""Exercise the installed valuesets commands without contacting the Hub."""

import json
from unittest.mock import patch

import pytest
import requests
from click.testing import CliRunner as ClickRunner
from linkml.validator.cli import cli as validate
from linkml_runtime import SchemaView
from typer.testing import CliRunner

from valuesets.cli import app
from valuesets.utils.huggingface import API, MAX_PAGES


runner = CliRunner()
repo = "ExampleLab/Vision.Model-1"
sha = "1234567890abcdef" * 2 + "12345678"
expand = ["hf-expand", "--publisher", "examplelab", "--task", "image-text-to-text"]


def metadata(repo_id=repo, task="image-text-to-text"):
    return {"id": repo_id, "sha": sha, "pipeline_tag": task, "tags": ["license:mit"],
            "library_name": "transformers"}


def response(data, status=200, cursor=None):
    result = requests.Response()
    result.status_code = status
    result._content = json.dumps(data).encode()
    if cursor:
        result.headers["Link"] = f'<{API}?cursor={cursor}>; rel="next"'
    return result


@pytest.fixture
def get():
    with patch("valuesets.utils.huggingface.requests.get", autospec=True) as mock:
        yield mock


@pytest.mark.parametrize("revision,path", [(None, ""), ("refs/pr/2", "/revision/refs%2Fpr%2F2"),
                                            (sha, "/revision/" + sha)])
def test_resolve_canonical_revision(get, revision, path):
    get.return_value = response(metadata())
    args = ["hf-resolve", repo.lower()]
    if revision:
        args.extend(["--revision", revision])
    result = runner.invoke(app, args)
    assert result.exit_code == 0, result.output
    assert get.call_args.args == (f"{API}/{repo.lower()}{path}",)
    assert json.loads(result.stdout) == {
        "id": repo, "publisher": "ExampleLab", "revision_sha": sha,
        "source": f"{API}/{repo}/revision/{sha}", "library_name": "transformers",
        "pipeline_tag": "image-text-to-text", "license": "mit",
    }


def test_expand_paginated_and_validate(get, tmp_path):
    other = "ExampleLab/Second"
    calls = []

    def page(url, params, timeout):
        assert url == API and timeout > 0
        assert params["author"] == "examplelab" and params["pipeline_tag"] == "image-text-to-text"
        calls.append(params.get("cursor"))
        if not params.get("cursor"):
            assert params["limit"] == 2
            return response([metadata("OtherLab/first"), metadata(repo, "text-generation"),
                             metadata()], cursor="next-page")
        assert params["limit"] == 2
        return response([metadata(), metadata(other), metadata("ExampleLab/Extra")], cursor="unused")

    get.side_effect = page
    path = tmp_path / "models.yaml"
    result = runner.invoke(app, [*expand, "--limit", "2", "-o", str(path)])
    assert result.exit_code == 0, result.output
    assert calls == [None, "next-page"]
    values = SchemaView(str(path)).get_enum("HuggingFaceModelEnum").permissible_values
    assert list(values) == [repo, other]
    assert values[repo].annotations["revision_sha"].value == sha
    assert values[repo].see_also == [f"{API}/{repo}/revision/{sha}"]
    selection = tmp_path / "selection.json"
    for value, valid in [(repo, True), ("ExampleLab/Extra", False)]:
        selection.write_text(json.dumps({"model": value}))
        result = ClickRunner().invoke(validate, ["-s", str(path), "-C", "ModelSelection", str(selection)])
        assert (result.exit_code == 0) == valid, result.output


@pytest.mark.parametrize("args", [
    ["hf-resolve", "missing-publisher"], ["hf-resolve", "../anything"],
    ["hf-expand"], ["hf-expand", "--task", "text-generation"],
    ["hf-expand", "--publisher", "ExampleLab"], [*expand, "--limit", "0"],
    [*expand, "--limit", "101"], ["list-enums"],
])
def test_offline_without_valid_selection(get, args):
    result = runner.invoke(app, args)
    assert (result.exit_code == 0) == (args == ["list-enums"])
    get.assert_not_called()


@pytest.mark.parametrize("status", [401, 403, 404, 429, 503])
def test_http_failure(get, status):
    get.return_value = response({}, status)
    result = runner.invoke(app, ["hf-resolve", repo])
    assert result.exit_code == 1 and str(status) in result.output


def test_expansion_failure_keeps_existing_output(get, tmp_path):
    get.side_effect = [response([metadata()], cursor="next"), requests.Timeout("timed out")]
    path = tmp_path / "existing.yaml"
    path.write_text("previous selection")
    result = runner.invoke(app, [*expand, "-o", str(path)])
    assert result.exit_code == 1 and "timed out" in result.output
    assert path.read_text() == "previous selection"


@pytest.mark.parametrize("data", [[], [{**metadata(), "sha": "main"}]])
def test_no_unpinned_or_empty_enum(get, data):
    get.return_value = response(data)
    result = runner.invoke(app, expand)
    assert result.exit_code == 1 and "permissible_values" not in result.output


def test_repeated_cursor(get):
    get.return_value = response([metadata()], cursor="same")
    assert runner.invoke(app, expand).exit_code == 1
    assert get.call_count == 2


@pytest.mark.parametrize("irrelevant", [
    metadata("OtherLab/First"),
    {"id": "OtherLab/MissingSHA", "pipeline_tag": "image-text-to-text"},
    {**metadata(task="text-generation"), "tags": None},
])
def test_one_match_after_filtered_page(get, irrelevant):
    get.side_effect = [response([irrelevant], cursor="next"), response([metadata()])]
    result = runner.invoke(app, [*expand, "--limit", "1"])
    assert result.exit_code == 0, result.output
    assert repo in result.stdout
    assert get.call_count == 2


def test_filtered_pages_have_a_hard_request_budget(get):
    get.side_effect = [response([], cursor=str(n)) for n in range(MAX_PAGES)]
    result = runner.invoke(app, [*expand, "--limit", "1"])
    assert result.exit_code == 1 and "request budget" in result.output
    assert get.call_count == MAX_PAGES


def test_serialization_failure_preserves_output(get, tmp_path):
    get.return_value = response([metadata()])
    path = tmp_path / "selection.yaml"
    path.write_bytes(b"prior snapshot\n")

    def fail_after_write(self, data, stream):
        stream.write("partial document")
        raise ValueError("serialization failed")

    with patch("ruamel.yaml.YAML.dump", fail_after_write):
        result = runner.invoke(app, [*expand, "-o", str(path)])
    assert result.exit_code != 0
    assert path.read_bytes() == b"prior snapshot\n"
    assert list(tmp_path.iterdir()) == [path]
