"""Resolve public Hugging Face model metadata into reproducible LinkML values."""

import re
from urllib.parse import parse_qs, quote, urlsplit

import requests


API = "https://huggingface.co/api/models"
MAX_MODELS = 100
MAX_PAGES = 10
# Hub repository names may contain periods, underscores and hyphens.
NAME = r"[\w-][\w.-]{0,95}"
REPO = re.compile(rf"{NAME}/{NAME}", re.ASCII)
FIELDS = ["sha", "pipeline_tag", "library_name", "tags"]


class HubError(ValueError):
    """Invalid selection, unavailable metadata, or an unsuccessful Hub request."""


def _get(url, params):
    try:
        response = requests.get(url, params=params, timeout=15)
        if response.status_code in (401, 403, 404):
            raise HubError(f"Hub resource missing or inaccessible (HTTP {response.status_code}): {url}")
        response.raise_for_status()
        return response.json(), response.links
    except requests.RequestException as exc:
        raise HubError(f"Could not read Hugging Face metadata: {exc}") from exc


def _metadata(row):
    if not isinstance(row, dict):
        raise HubError("Expected a model metadata object from the Hub")
    repo = row.get("id")
    sha = row.get("sha")
    if not isinstance(repo, str) or not REPO.fullmatch(repo):
        raise HubError("Hub returned an invalid publisher/repository ID")
    if not isinstance(sha, str) or not re.fullmatch(r"[0-9a-f]{40}", sha):
        raise HubError(f"Hub returned no valid commit SHA for {repo}")
    tags = row.get("tags", [])
    if not isinstance(tags, list) or not all(isinstance(tag, str) for tag in tags):
        raise HubError(f"Invalid metadata tags for {repo}")
    model = {
        "id": repo,
        "publisher": repo.split("/")[0],
        "revision_sha": sha,
        "source": f"{API}/{repo}/revision/{sha}",
    }
    for key in ("pipeline_tag", "library_name"):
        if isinstance(row.get(key), str):
            model[key] = row[key]
    for tag in tags:
        if tag.startswith("license:"):
            model["license"] = tag.removeprefix("license:")
            break
    return model


def resolve_model(repo_id: str, revision: str | None = None) -> dict:
    """Read one exact model or revision via the Hub metadata endpoint."""
    if not REPO.fullmatch(repo_id):
        raise HubError("Expected a model ID of the form publisher/repository")
    url = f"{API}/{repo_id}"
    if revision is not None:
        if not revision.strip() or revision in (".", ".."):
            raise HubError("Expected a nonempty Git revision")
        url += "/revision/" + quote(revision, safe="")
    row, _ = _get(url, {"expand": FIELDS})
    return _metadata(row)


def expand_models(publisher: str, task: str, limit: int) -> dict:
    """Materialize a bounded publisher and pipeline selection as a LinkML schema."""
    if not re.fullmatch(NAME, publisher, re.ASCII) or not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", task):
        raise HubError("Expected a publisher name and a pipeline task such as image-text-to-text")
    if not 1 <= limit <= MAX_MODELS:
        raise HubError(f"Limit must be between 1 and {MAX_MODELS}")
    params = {"author": publisher, "pipeline_tag": task, "expand": FIELDS, "limit": min(limit, 50)}
    values = {}
    seen_cursors = set()
    # Bound HTTP calls even if a server repeats or ignores the requested filters.
    for _ in range(MAX_PAGES):
        rows, links = _get(API, params)
        if not isinstance(rows, list):
            raise HubError("Expected a list of models from the Hub")
        for row in rows:
            if not isinstance(row, dict) or row.get("pipeline_tag") != task:
                continue
            repo_id = row.get("id")
            if not isinstance(repo_id, str) or repo_id.partition("/")[0].casefold() != publisher.casefold():
                continue
            model = _metadata(row)
            repo = model.pop("id")
            source = model.pop("source")
            values[repo] = {"see_also": [source], "annotations": model}
            if len(values) == limit:
                break
        if len(values) == limit or "next" not in links:
            break
        # Only reuse the opaque cursor. Every page uses the same endpoint and filters.
        cursor = parse_qs(urlsplit(links["next"].get("url", "")).query).get("cursor", [])
        if len(cursor) != 1 or cursor[0] in seen_cursors:
            raise HubError("Hub returned an invalid or repeated pagination cursor")
        seen_cursors.add(cursor[0])
        params["cursor"] = cursor[0]
    else:
        raise HubError("Hub pagination exceeded the request budget")
    if not values:
        raise HubError("No models matched the publisher and pipeline task")
    return {
        "id": "https://w3id.org/valuesets/huggingface_models",
        "name": "huggingface_models",
        "prefixes": {"linkml": "https://w3id.org/linkml/"},
        "imports": ["linkml:types"],
        "enums": {"HuggingFaceModelEnum": {
            "annotations": {"publisher": publisher, "pipeline_tag": task, "limit": limit},
            "permissible_values": values,
        }},
        "classes": {"ModelSelection": {"attributes": {
            "model": {"range": "HuggingFaceModelEnum", "required": True},
        }}},
    }
