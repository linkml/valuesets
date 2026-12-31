"""
Frontier AI Model Value Sets

A hierarchical value set of frontier large language / foundation models, organized as provider > model family > specific model release. Leaf nodes use the canonical model identifier as used in the providers' APIs and "/model" selectors (e.g. claude-opus-4-8, gpt-5.5, gemini-3.5-flash). Intermediate nodes group models by developer and family. Per-model metadata (knowledge/training cutoff, context window, max output tokens, release date, links to model cards) is attached as annotations and see_also links where available.
This selection includes general-purpose language, coding and multimodal releases. Existing codes retain their historical meaning. New leaves identify a release by its developer's API ID or published checkpoint name. Dates on newer entries record when the linked sources were checked (UTC). CBorg input limits apply to the listed deployment; context_window is the developer's total context.

Generated from: computing/frontier_ai_models.yaml
"""

from __future__ import annotations

from valuesets.generators.rich_enum import RichEnum

class FrontierModelEnum(RichEnum):
    """
    Hierarchical enumeration of frontier AI models. The hierarchy has three tiers: developer (e.g. ANTHROPIC), model family (e.g. CLAUDE_OPUS), and specific model release identified by its canonical API model id (e.g. claude-opus-4-8). Intermediate developer and family nodes are uppercase categorical values; leaf nodes are the verbatim API identifiers.
    """
    # Enum members
    ANTHROPIC = "ANTHROPIC"
    CLAUDE_OPUS = "CLAUDE_OPUS"
    CLAUDE_OPUS_5 = "claude-opus-5"
    CLAUDE_OPUS_5_5 = "claude-opus-5-5"
    CLAUDE_OPUS_4_8 = "claude-opus-4-8"
    CLAUDE_OPUS_4_7 = "claude-opus-4-7"
    CLAUDE_OPUS_4_6 = "claude-opus-4-6"
    CLAUDE_OPUS_4_5 = "claude-opus-4-5"
    CLAUDE_SONNET = "CLAUDE_SONNET"
    CLAUDE_SONNET_5 = "claude-sonnet-5"
    CLAUDE_SONNET_5_5 = "claude-sonnet-5-5"
    CLAUDE_SONNET_4_6 = "claude-sonnet-4-6"
    CLAUDE_SONNET_4_5 = "claude-sonnet-4-5"
    CLAUDE_HAIKU = "CLAUDE_HAIKU"
    CLAUDE_HAIKU_5_5 = "claude-haiku-5-5"
    CLAUDE_HAIKU_4_5 = "claude-haiku-4-5"
    CLAUDE_FABLE = "CLAUDE_FABLE"
    CLAUDE_FABLE_5_1 = "claude-fable-5-1"
    CLAUDE_FABLE_5_2 = "claude-fable-5-2"
    CLAUDE_FABLE_5 = "claude-fable-5"
    CLAUDE_MYTHOS = "CLAUDE_MYTHOS"
    CLAUDE_MYTHOS_5 = "claude-mythos-5"
    OPENAI = "OPENAI"
    GPT_6 = "GPT_6"
    GPT_6_ASTRA = "gpt-6-astra"
    GPT_6_SOL = "gpt-6-sol"
    GPT_6_LUNA = "gpt-6-luna"
    GPT_6_1 = "GPT_6_1"
    GPT_6_1_SOL = "gpt-6.1-sol"
    GPT_6_1_TERRA = "gpt-6.1-terra"
    GPT_6_2 = "GPT_6_2"
    GPT_6_2_ASTRA = "gpt-6.2-astra"
    GPT_6_2_SOL = "gpt-6.2-sol"
    GPT_6_3 = "GPT_6_3"
    GPT_6_3_ASTRA = "gpt-6.3-astra"
    GPT_5 = "GPT_5"
    GPT_5_6_SOL = "gpt-5.6-sol"
    GPT_5_6_TERRA = "gpt-5.6-terra"
    GPT_5_6_LUNA = "gpt-5.6-luna"
    GPT_5_5_PRO = "gpt-5.5-pro"
    GPT_5_3_CODEX = "gpt-5.3-codex"
    GPT_5_5 = "gpt-5.5"
    GPT_5_4 = "gpt-5.4"
    GPT_5_4_MINI = "gpt-5.4-mini"
    GPT_5_2 = "gpt-5.2"
    GPT_5_2_CODEX = "gpt-5.2-codex"
    GOOGLE = "GOOGLE"
    GEMINI_4 = "GEMINI_4"
    GEMINI_4_ARGON = "gemini-4-argon"
    GEMINI_4_CARBON = "gemini-4-carbon"
    GEMINI_4_HYDROGEN = "gemini-4-hydrogen"
    GEMINI_4_NEON = "gemini-4-neon"
    GEMINI_3 = "GEMINI_3"
    GEMINI_3_7_FLASH = "gemini-3.7-flash"
    GEMINI_3_8_FLASH = "gemini-3.8-flash"
    GEMINI_3_5_FLASH = "gemini-3.5-flash"
    GEMINI_3_1_PRO_PREVIEW = "gemini-3.1-pro-preview"
    GEMINI_3_FLASH_PREVIEW = "gemini-3-flash-preview"
    GEMINI_3_1_FLASH_LITE = "gemini-3.1-flash-lite"
    GEMINI_2_5 = "GEMINI_2_5"
    GEMINI_2_5_PRO = "gemini-2.5-pro"
    GEMINI_2_5_FLASH = "gemini-2.5-flash"
    GEMINI_2_5_FLASH_LITE = "gemini-2.5-flash-lite"
    XAI = "XAI"
    GROK_4 = "GROK_4"
    GROK_4_7 = "grok-4.7"
    GROK_4_3 = "grok-4.3"
    GROK_4_20_0309_REASONING = "grok-4.20-0309-reasoning"
    GROK_4_0709 = "grok-4-0709"
    GROK_CODE = "GROK_CODE"
    GROK_CODE_FAST_1 = "grok-code-fast-1"
    META = "META"
    LLAMA_4 = "LLAMA_4"
    LLAMA_4_MAVERICK = "llama-4-maverick"
    LLAMA_4_SCOUT = "llama-4-scout"
    DEEPSEEK = "DEEPSEEK"
    DEEPSEEK_MODELS = "DEEPSEEK_MODELS"
    DEEPSEEK_FLASH = "deepseek-flash"
    DEEPSEEK_V4_PRO = "deepseek-v4-pro"
    DEEPSEEK_CHAT = "deepseek-chat"
    DEEPSEEK_REASONER = "deepseek-reasoner"
    MISTRAL = "MISTRAL"
    MISTRAL_LARGE = "MISTRAL_LARGE"
    MISTRAL_LARGE_4_0 = "mistral-large-4-0"
    MISTRAL_LARGE_3 = "mistral-large-3"
    MOONSHOT = "MOONSHOT"
    KIMI = "KIMI"
    KIMI_K3 = "kimi-k3"
    KIMI_K3_1_PRO = "kimi-k3.1-pro"
    KIMI_K2_6 = "kimi-k2.6"
    ZAI = "ZAI"
    GLM = "GLM"
    GLM_5_3 = "glm-5.3"
    ALIBABA = "ALIBABA"
    QWEN = "QWEN"
    QWEN3_8_2_4T_A95B = "Qwen3.8-2.4T-A95B"

# Set metadata after class creation
FrontierModelEnum._metadata = {
    "ANTHROPIC": {'description': 'Models developed by Anthropic (the Claude family)', 'annotations': {'node_type': 'developer', 'homepage': 'https://www.anthropic.com'}},
    "CLAUDE_OPUS": {'description': "Claude Opus - Anthropic's most capable Opus-tier model family", 'annotations': {'node_type': 'family', 'tier': 'most capable'}},
    "CLAUDE_OPUS_5": {'description': "Version 5 of Anthropic's Claude Opus model.", 'annotations': {'node_type': 'model', 'developer': 'Anthropic', 'api_model_id': 'claude-opus-5', 'cborg_underlying_model': 'vertex_ai/claude-opus-5', 'max_input_tokens': 1000000, 'max_output_tokens': 128000, 'source_checked': '2026-12-14'}},
    "CLAUDE_OPUS_5_5": {'description': "Version 5.5 of Anthropic's Claude Opus model.", 'annotations': {'node_type': 'model', 'developer': 'Anthropic', 'api_model_id': 'claude-opus-5-5', 'cborg_underlying_model': 'vertex_ai/claude-opus-5-5', 'max_input_tokens': 1000000, 'max_output_tokens': 128000, 'context_window': 1000000, 'knowledge_cutoff': '2026-06', 'training_cutoff': '2026-06', 'source_checked': '2026-12-14'}},
    "CLAUDE_OPUS_4_8": {'description': 'Claude Opus 4.8 - an Opus-tier model for long-horizon agentic work, knowledge work, and memory. Adaptive thinking only.', 'annotations': {'node_type': 'model', 'api_model_id': 'claude-opus-4-8', 'developer': 'Anthropic', 'context_window': 1000000, 'max_output_tokens': 128000, 'input_usd_per_mtok': 5.0, 'output_usd_per_mtok': 25.0}, 'aliases': ['Opus 4.8', 'opus']},
    "CLAUDE_OPUS_4_7": {'description': 'Claude Opus 4.7 - previous-generation Opus; highly autonomous, strong on long-horizon agentic work, vision, and memory. Adaptive thinking only.', 'annotations': {'node_type': 'model', 'api_model_id': 'claude-opus-4-7', 'developer': 'Anthropic', 'context_window': 1000000, 'max_output_tokens': 128000}, 'aliases': ['Opus 4.7']},
    "CLAUDE_OPUS_4_6": {'description': 'Claude Opus 4.6 - older Opus model supporting adaptive thinking and 128K max output tokens.', 'annotations': {'node_type': 'model', 'api_model_id': 'claude-opus-4-6', 'developer': 'Anthropic', 'context_window': 1000000, 'max_output_tokens': 128000}, 'aliases': ['Opus 4.6']},
    "CLAUDE_OPUS_4_5": {'description': 'Claude Opus 4.5 - legacy Opus model (still active).', 'annotations': {'node_type': 'model', 'api_model_id': 'claude-opus-4-5', 'full_model_id': 'claude-opus-4-5-20251101', 'developer': 'Anthropic'}, 'aliases': ['Opus 4.5']},
    "CLAUDE_SONNET": {'description': "Claude Sonnet - Anthropic's balanced speed / intelligence family", 'annotations': {'node_type': 'family', 'tier': 'balanced'}},
    "CLAUDE_SONNET_5": {'description': "Version 5 of Anthropic's Claude Sonnet model.", 'annotations': {'node_type': 'model', 'developer': 'Anthropic', 'api_model_id': 'claude-sonnet-5', 'cborg_underlying_model': 'vertex_ai/claude-sonnet-5', 'max_input_tokens': 1000000, 'max_output_tokens': 128000, 'source_checked': '2026-12-14'}},
    "CLAUDE_SONNET_5_5": {'description': "Version 5.5 of Anthropic's Claude Sonnet model.", 'annotations': {'node_type': 'model', 'developer': 'Anthropic', 'api_model_id': 'claude-sonnet-5-5', 'cborg_underlying_model': 'vertex_ai/claude-sonnet-5-5', 'max_input_tokens': 1000000, 'max_output_tokens': 128000, 'context_window': 1000000, 'knowledge_cutoff': '2026-06', 'training_cutoff': '2026-06', 'source_checked': '2026-12-14'}},
    "CLAUDE_SONNET_4_6": {'description': "Claude Sonnet 4.6 - Anthropic's best combination of speed and intelligence. Supports adaptive thinking.", 'annotations': {'node_type': 'model', 'api_model_id': 'claude-sonnet-4-6', 'developer': 'Anthropic', 'context_window': 1000000, 'max_output_tokens': 64000, 'input_usd_per_mtok': 3.0, 'output_usd_per_mtok': 15.0}, 'aliases': ['Sonnet 4.6', 'sonnet']},
    "CLAUDE_SONNET_4_5": {'description': 'Claude Sonnet 4.5 - legacy Sonnet model (still active).', 'annotations': {'node_type': 'model', 'api_model_id': 'claude-sonnet-4-5', 'full_model_id': 'claude-sonnet-4-5-20250929', 'developer': 'Anthropic'}, 'aliases': ['Sonnet 4.5']},
    "CLAUDE_HAIKU": {'description': "Claude Haiku - Anthropic's fastest and most cost-effective family", 'annotations': {'node_type': 'family', 'tier': 'fast'}},
    "CLAUDE_HAIKU_5_5": {'description': "Version 5.5 of Anthropic's Claude Haiku model.", 'annotations': {'node_type': 'model', 'developer': 'Anthropic', 'api_model_id': 'claude-haiku-5-5', 'cborg_underlying_model': 'vertex_ai/claude-haiku-5-5', 'max_input_tokens': 1000000, 'max_output_tokens': 128000, 'context_window': 1000000, 'knowledge_cutoff': '2026-06', 'training_cutoff': '2026-06', 'source_checked': '2026-12-14'}},
    "CLAUDE_HAIKU_4_5": {'description': "Claude Haiku 4.5 - Anthropic's fastest and most cost-effective model for simple, latency-sensitive tasks.", 'annotations': {'node_type': 'model', 'api_model_id': 'claude-haiku-4-5', 'full_model_id': 'claude-haiku-4-5-20251001', 'developer': 'Anthropic', 'context_window': 200000, 'max_output_tokens': 64000, 'input_usd_per_mtok': 1.0, 'output_usd_per_mtok': 5.0}, 'aliases': ['Haiku 4.5', 'haiku']},
    "CLAUDE_FABLE": {'description': "Claude Fable - Anthropic's most capable widely released model family, for the most demanding reasoning and long-horizon agentic work.", 'annotations': {'node_type': 'family', 'tier': 'frontier'}},
    "CLAUDE_FABLE_5_1": {'description': "Version 5.1 of Anthropic's Claude Fable model.", 'annotations': {'node_type': 'model', 'developer': 'Anthropic', 'api_model_id': 'claude-fable-5-1', 'cborg_underlying_model': 'vertex_ai/claude-fable-5-1', 'max_input_tokens': 1000000, 'max_output_tokens': 128000, 'release_date': '2026-09-01', 'source_checked': '2026-12-14'}},
    "CLAUDE_FABLE_5_2": {'description': "Version 5.2 of Anthropic's Claude Fable model.", 'annotations': {'node_type': 'model', 'developer': 'Anthropic', 'api_model_id': 'claude-fable-5-2', 'cborg_underlying_model': 'vertex_ai/claude-fable-5-2', 'max_input_tokens': 1000000, 'max_output_tokens': 128000, 'context_window': 1000000, 'knowledge_cutoff': '2026-06', 'training_cutoff': '2026-06', 'release_date': '2026-11-09', 'source_checked': '2026-12-14'}},
    "CLAUDE_FABLE_5": {'description': 'Claude Fable 5 - the initial Fable release. Thinking is always on; raw chain of thought is never returned. Requires 30-day data retention.', 'annotations': {'node_type': 'model', 'api_model_id': 'claude-fable-5', 'developer': 'Anthropic', 'context_window': 1000000, 'max_output_tokens': 128000, 'input_usd_per_mtok': 10.0, 'output_usd_per_mtok': 50.0}, 'aliases': ['Fable 5', 'fable']},
    "CLAUDE_MYTHOS": {'description': 'Claude Mythos - same capabilities and API behavior as Claude Fable, available exclusively through Project Glasswing.', 'annotations': {'node_type': 'family', 'tier': 'frontier', 'availability': 'Project Glasswing only'}},
    "CLAUDE_MYTHOS_5": {'description': 'Claude Mythos 5 - same capabilities, pricing, limits, and API behavior as Claude Fable 5; available only through Project Glasswing.', 'annotations': {'node_type': 'model', 'api_model_id': 'claude-mythos-5', 'developer': 'Anthropic', 'context_window': 1000000, 'max_output_tokens': 128000}, 'aliases': ['Mythos 5']},
    "OPENAI": {'description': 'Models developed by OpenAI (the GPT family)', 'annotations': {'node_type': 'developer', 'homepage': 'https://openai.com'}},
    "GPT_6": {'description': 'OpenAI GPT-6 release family.', 'annotations': {'node_type': 'family'}},
    "GPT_6_ASTRA": {'description': 'Astra model in the GPT-6 release.', 'annotations': {'node_type': 'model', 'developer': 'OpenAI', 'api_model_id': 'gpt-6-astra', 'cborg_underlying_model': 'openai/gpt-6-astra', 'max_input_tokens': 922000, 'max_output_tokens': 128000, 'context_window': 1050000, 'knowledge_cutoff': '2026-04-30', 'release_date': '2026-09-03', 'source_checked': '2026-12-14'}},
    "GPT_6_SOL": {'description': 'Sol model in the GPT-6 release.', 'annotations': {'node_type': 'model', 'developer': 'OpenAI', 'api_model_id': 'gpt-6-sol', 'cborg_underlying_model': 'openai/gpt-6-sol', 'max_input_tokens': 922000, 'max_output_tokens': 128000, 'context_window': 1050000, 'knowledge_cutoff': '2026-04-20', 'release_date': '2026-09-22', 'source_checked': '2026-12-14'}},
    "GPT_6_LUNA": {'description': 'Luna model in the GPT-6 release.', 'annotations': {'node_type': 'model', 'developer': 'OpenAI', 'api_model_id': 'gpt-6-luna', 'cborg_underlying_model': 'openai/gpt-6-luna', 'max_input_tokens': 922000, 'max_output_tokens': 128000, 'context_window': 1050000, 'knowledge_cutoff': '2026-05-18', 'release_date': '2026-09-22', 'source_checked': '2026-12-14'}},
    "GPT_6_1": {'description': 'OpenAI GPT-6.1 release family.', 'annotations': {'node_type': 'family'}},
    "GPT_6_1_SOL": {'description': 'Sol model in the GPT-6.1 release.', 'annotations': {'node_type': 'model', 'developer': 'OpenAI', 'api_model_id': 'gpt-6.1-sol', 'cborg_underlying_model': 'openai/gpt-6.1-sol', 'max_input_tokens': 922000, 'max_output_tokens': 128000, 'context_window': 1050000, 'knowledge_cutoff': '2026-04-30', 'release_date': '2026-09-29', 'source_checked': '2026-12-14'}},
    "GPT_6_1_TERRA": {'description': 'Terra model in the GPT-6.1 release.', 'annotations': {'node_type': 'model', 'developer': 'OpenAI', 'api_model_id': 'gpt-6.1-terra', 'cborg_underlying_model': 'openai/gpt-6.1-terra', 'max_input_tokens': 922000, 'max_output_tokens': 128000, 'context_window': 1050000, 'knowledge_cutoff': '2026-06-01', 'release_date': '2026-10-26', 'source_checked': '2026-12-14'}},
    "GPT_6_2": {'description': 'OpenAI GPT-6.2 release family.', 'annotations': {'node_type': 'family'}},
    "GPT_6_2_ASTRA": {'description': 'Astra model in the GPT-6.2 release.', 'annotations': {'node_type': 'model', 'developer': 'OpenAI', 'api_model_id': 'gpt-6.2-astra', 'cborg_underlying_model': 'openai/gpt-6.2-astra', 'max_input_tokens': 922000, 'max_output_tokens': 128000, 'context_window': 1050000, 'knowledge_cutoff': '2026-05-18', 'release_date': '2026-11-17', 'source_checked': '2026-12-14'}},
    "GPT_6_2_SOL": {'description': 'Sol model in the GPT-6.2 release.', 'annotations': {'node_type': 'model', 'developer': 'OpenAI', 'api_model_id': 'gpt-6.2-sol', 'cborg_underlying_model': 'openai/gpt-6.2-sol', 'max_input_tokens': 922000, 'max_output_tokens': 128000, 'context_window': 1050000, 'knowledge_cutoff': '2026-06-01', 'release_date': '2026-11-17', 'source_checked': '2026-12-14'}},
    "GPT_6_3": {'description': 'OpenAI GPT-6.3 release family.', 'annotations': {'node_type': 'family'}},
    "GPT_6_3_ASTRA": {'description': 'Astra model in the GPT-6.3 release.', 'annotations': {'node_type': 'model', 'developer': 'OpenAI', 'api_model_id': 'gpt-6.3-astra', 'context_window': 1050000, 'knowledge_cutoff': '2026-05-18', 'release_date': '2026-12-11', 'max_input_tokens': 922000, 'max_input_tokens_source': 'https://developers.openai.com/api/docs/models/gpt-6.3-astra', 'max_output_tokens': 128000, 'source_checked': '2026-12-24'}},
    "GPT_5": {'description': "GPT-5 - OpenAI's frontier model family for coding and professional work", 'annotations': {'node_type': 'family', 'tier': 'frontier'}},
    "GPT_5_6_SOL": {'description': 'Sol model in the GPT-5.6 release.', 'annotations': {'node_type': 'model', 'developer': 'OpenAI', 'api_model_id': 'gpt-5.6-sol', 'cborg_underlying_model': 'openai/gpt-5.6-sol', 'max_input_tokens': 922000, 'max_output_tokens': 128000, 'context_window': 1050000, 'knowledge_cutoff': '2026-02-16', 'source_checked': '2026-12-14'}},
    "GPT_5_6_TERRA": {'description': 'Terra model in the GPT-5.6 release.', 'annotations': {'node_type': 'model', 'developer': 'OpenAI', 'api_model_id': 'gpt-5.6-terra', 'cborg_underlying_model': 'openai/gpt-5.6-terra', 'max_input_tokens': 922000, 'max_output_tokens': 128000, 'context_window': 1050000, 'knowledge_cutoff': '2026-02-16', 'source_checked': '2026-12-14'}},
    "GPT_5_6_LUNA": {'description': 'Luna model in the GPT-5.6 release.', 'annotations': {'node_type': 'model', 'developer': 'OpenAI', 'api_model_id': 'gpt-5.6-luna', 'cborg_underlying_model': 'openai/gpt-5.6-luna', 'max_input_tokens': 922000, 'max_output_tokens': 128000, 'context_window': 1050000, 'knowledge_cutoff': '2026-02-16', 'source_checked': '2026-12-14'}},
    "GPT_5_5_PRO": {'description': 'GPT-5 series model for complex reasoning.', 'annotations': {'node_type': 'model', 'developer': 'OpenAI', 'api_model_id': 'gpt-5.5-pro', 'cborg_underlying_model': 'openai/gpt-5.5-pro', 'max_input_tokens': 1050000, 'max_output_tokens': 128000, 'source_checked': '2026-12-14'}},
    "GPT_5_3_CODEX": {'description': 'GPT-5 series model for coding.', 'annotations': {'node_type': 'model', 'developer': 'OpenAI', 'api_model_id': 'gpt-5.3-codex', 'cborg_underlying_model': 'openai/gpt-5.3-codex', 'max_input_tokens': 272000, 'max_output_tokens': 128000, 'source_checked': '2026-12-14'}},
    "GPT_5_5": {'description': 'GPT-5.5 model for coding and professional work.', 'annotations': {'node_type': 'model', 'api_model_id': 'gpt-5.5', 'developer': 'OpenAI', 'training_cutoff': '2025-12-01', 'context_window': 1000000}, 'aliases': ['GPT-5.5']},
    "GPT_5_4": {'description': 'GPT-5.4 - a more affordable model for coding and professional work.', 'annotations': {'node_type': 'model', 'api_model_id': 'gpt-5.4', 'developer': 'OpenAI', 'training_cutoff': '2025-08-31', 'context_window': 1000000}, 'aliases': ['GPT-5.4']},
    "GPT_5_4_MINI": {'description': "GPT-5.4 mini - OpenAI's strongest mini model for coding, computer use, and subagents; lower latency and cost.", 'annotations': {'node_type': 'model', 'api_model_id': 'gpt-5.4-mini', 'developer': 'OpenAI', 'training_cutoff': '2025-08-31', 'context_window': 400000}, 'aliases': ['GPT-5.4 mini']},
    "GPT_5_2": {'description': 'GPT-5.2 - previous frontier model for complex professional work.', 'annotations': {'node_type': 'model', 'api_model_id': 'gpt-5.2', 'developer': 'OpenAI'}, 'aliases': ['GPT-5.2']},
    "GPT_5_2_CODEX": {'description': 'GPT-5.2-Codex - coding-specialized variant for API-authenticated Codex workflows.', 'annotations': {'node_type': 'model', 'api_model_id': 'gpt-5.2-codex', 'developer': 'OpenAI', 'specialization': 'coding'}, 'aliases': ['GPT-5.2 Codex']},
    "GOOGLE": {'description': 'Models developed by Google DeepMind (the Gemini family)', 'annotations': {'node_type': 'developer', 'homepage': 'https://deepmind.google'}},
    "GEMINI_4": {'description': 'Google DeepMind Gemini 4 multimodal model family.', 'annotations': {'node_type': 'family'}},
    "GEMINI_4_ARGON": {'description': 'Gemini 4 Argon release on Google Cloud.', 'annotations': {'node_type': 'model', 'developer': 'Google DeepMind', 'api_model_id': 'gemini-4-argon', 'release_date': '2026-10-13', 'source_checked': '2026-12-14'}},
    "GEMINI_4_CARBON": {'description': 'Gemini 4 Carbon release on Google Cloud.', 'annotations': {'node_type': 'model', 'developer': 'Google DeepMind', 'api_model_id': 'gemini-4-carbon', 'release_date': '2026-11-10', 'source_checked': '2026-12-14'}},
    "GEMINI_4_HYDROGEN": {'description': 'Gemini 4 Hydrogen release on Google Cloud.', 'annotations': {'node_type': 'model', 'developer': 'Google DeepMind', 'api_model_id': 'gemini-4-hydrogen', 'release_date': '2026-11-12', 'source_checked': '2026-12-14'}},
    "GEMINI_4_NEON": {'description': 'Gemini 4 Neon release on Google Cloud.', 'annotations': {'node_type': 'model', 'developer': 'Google DeepMind', 'api_model_id': 'gemini-4-neon', 'release_date': '2026-11-18', 'source_checked': '2026-12-14'}},
    "GEMINI_3": {'description': "Gemini 3 - Google's third-generation multimodal model family", 'annotations': {'node_type': 'family', 'tier': 'frontier'}},
    "GEMINI_3_7_FLASH": {'description': 'Multimodal Gemini Flash model.', 'annotations': {'node_type': 'model', 'developer': 'Google DeepMind', 'api_model_id': 'gemini-3.7-flash', 'cborg_underlying_model': 'vertex_ai/gemini-3.7-flash', 'max_input_tokens': 1048576, 'max_output_tokens': 65536, 'release_date': '2026-08-13', 'source_checked': '2026-12-14'}},
    "GEMINI_3_8_FLASH": {'description': 'Multimodal Gemini Flash model.', 'annotations': {'node_type': 'model', 'developer': 'Google DeepMind', 'api_model_id': 'gemini-3.8-flash', 'max_input_tokens': 1048576, 'max_output_tokens': 65536, 'release_date': '2026-09-02', 'source_checked': '2026-12-14'}},
    "GEMINI_3_5_FLASH": {'description': 'Gemini 3.5 Flash, a multimodal model for agentic and coding tasks.', 'annotations': {'node_type': 'model', 'api_model_id': 'gemini-3.5-flash', 'developer': 'Google DeepMind', 'release_date': '2026-05-19', 'context_window': 1000000}, 'aliases': ['Gemini 3.5 Flash']},
    "GEMINI_3_1_PRO_PREVIEW": {'description': 'Gemini 3.1 Pro - reasoning-first model optimized for complex agentic workflows and coding, with adaptive thinking and integrated grounding.', 'annotations': {'node_type': 'model', 'api_model_id': 'gemini-3.1-pro-preview', 'developer': 'Google DeepMind', 'context_window': 1000000}, 'aliases': ['Gemini 3.1 Pro']},
    "GEMINI_3_FLASH_PREVIEW": {'description': 'Gemini 3 Flash - frontier-class performance at reduced cost.', 'annotations': {'node_type': 'model', 'api_model_id': 'gemini-3-flash-preview', 'developer': 'Google DeepMind'}, 'aliases': ['Gemini 3 Flash']},
    "GEMINI_3_1_FLASH_LITE": {'description': 'Gemini 3.1 Flash-Lite - most cost-efficient Gemini model, optimized for low latency and high-volume traffic.', 'annotations': {'node_type': 'model', 'api_model_id': 'gemini-3.1-flash-lite', 'developer': 'Google DeepMind'}, 'aliases': ['Gemini 3.1 Flash-Lite']},
    "GEMINI_2_5": {'description': "Gemini 2.5 - Google's previous-generation multimodal model family", 'annotations': {'node_type': 'family'}},
    "GEMINI_2_5_PRO": {'description': 'Gemini 2.5 Pro - high-capability model for complex reasoning and coding with adaptive thinking and a 1M token context.', 'annotations': {'node_type': 'model', 'api_model_id': 'gemini-2.5-pro', 'developer': 'Google DeepMind', 'context_window': 1000000}, 'aliases': ['Gemini 2.5 Pro']},
    "GEMINI_2_5_FLASH": {'description': 'Gemini 2.5 Flash - best price-performance for reasoning tasks.', 'annotations': {'node_type': 'model', 'api_model_id': 'gemini-2.5-flash', 'developer': 'Google DeepMind'}, 'aliases': ['Gemini 2.5 Flash']},
    "GEMINI_2_5_FLASH_LITE": {'description': 'Gemini 2.5 Flash-Lite - fastest and most budget-friendly option.', 'annotations': {'node_type': 'model', 'api_model_id': 'gemini-2.5-flash-lite', 'developer': 'Google DeepMind'}, 'aliases': ['Gemini 2.5 Flash-Lite']},
    "XAI": {'description': 'Models developed by xAI (the Grok family)', 'annotations': {'node_type': 'developer', 'homepage': 'https://x.ai'}},
    "GROK_4": {'description': "Grok 4 - xAI's reasoning-first flagship model family", 'annotations': {'node_type': 'family', 'tier': 'frontier'}},
    "GROK_4_7": {'description': 'Grok model for text and image inputs.', 'annotations': {'node_type': 'model', 'developer': 'xAI', 'api_model_id': 'grok-4.7', 'context_window': 500000, 'source_checked': '2026-12-14'}},
    "GROK_4_3": {'description': 'Grok 4.3 - a reasoning-first Grok release.', 'annotations': {'node_type': 'model', 'api_model_id': 'grok-4.3', 'developer': 'xAI', 'release_date': '2026-04-30', 'context_window': 1000000}, 'aliases': ['Grok 4.3']},
    "GROK_4_20_0309_REASONING": {'description': 'Grok 4.20 (reasoning) - agentic tool-calling model noted for a very low hallucination rate.', 'annotations': {'node_type': 'model', 'api_model_id': 'grok-4.20-0309-reasoning', 'developer': 'xAI', 'context_window': 1000000}, 'aliases': ['Grok 4.20']},
    "GROK_4_0709": {'description': 'Grok 4 - earlier Grok 4 release.', 'annotations': {'node_type': 'model', 'api_model_id': 'grok-4-0709', 'developer': 'xAI', 'knowledge_cutoff': '2024-11'}, 'aliases': ['Grok 4']},
    "GROK_CODE": {'description': "Grok Code - xAI's dedicated agentic coding model family", 'annotations': {'node_type': 'family', 'specialization': 'coding'}},
    "GROK_CODE_FAST_1": {'description': 'Grok Code Fast 1 - dedicated agentic coding model.', 'annotations': {'node_type': 'model', 'api_model_id': 'grok-code-fast-1', 'developer': 'xAI', 'specialization': 'coding'}, 'aliases': ['Grok Code Fast']},
    "META": {'description': 'Open-weight models developed by Meta (the Llama family)', 'annotations': {'node_type': 'developer', 'homepage': 'https://www.llama.com', 'license': 'Llama Community License'}},
    "LLAMA_4": {'description': "Llama 4 - Meta's open-weight mixture-of-experts model family", 'annotations': {'node_type': 'family'}},
    "LLAMA_4_MAVERICK": {'description': 'Llama 4 Maverick - general-purpose open-weight chat model; highest MMLU among Llama 4 variants.', 'annotations': {'node_type': 'model', 'api_model_id': 'llama-4-maverick', 'developer': 'Meta'}, 'aliases': ['Llama 4 Maverick']},
    "LLAMA_4_SCOUT": {'description': 'Llama 4 Scout - open-weight model supporting very long context (up to 10M tokens).', 'annotations': {'node_type': 'model', 'api_model_id': 'llama-4-scout', 'developer': 'Meta', 'context_window': 10000000}, 'aliases': ['Llama 4 Scout']},
    "DEEPSEEK": {'description': 'Open-weight models developed by DeepSeek', 'annotations': {'node_type': 'developer', 'homepage': 'https://www.deepseek.com'}},
    "DEEPSEEK_MODELS": {'description': 'DeepSeek - open-weight mixture-of-experts chat and reasoning models', 'annotations': {'node_type': 'family'}},
    "DEEPSEEK_FLASH": {'description': 'DeepSeek API release backed by DeepSeek-V4.1-Flash-1017.', 'annotations': {'node_type': 'model', 'developer': 'DeepSeek', 'api_model_id': 'deepseek-flash', 'model_version': 'DeepSeek-V4.1-Flash-1017', 'context_window': 1000000, 'source_checked': '2026-12-14'}},
    "DEEPSEEK_V4_PRO": {'description': 'DeepSeek API release backed by DeepSeek-V4-Pro-0813.', 'annotations': {'node_type': 'model', 'developer': 'DeepSeek', 'api_model_id': 'deepseek-v4-pro', 'model_version': 'DeepSeek-V4-Pro-0813', 'context_window': 1000000, 'source_checked': '2026-12-14'}},
    "DEEPSEEK_CHAT": {'description': 'DeepSeek-V3 (historically served as deepseek-chat) - open-weight MoE model activating ~37B of 671B parameters per token.', 'annotations': {'node_type': 'model', 'api_model_id': 'deepseek-chat', 'developer': 'DeepSeek'}, 'aliases': ['DeepSeek-V3', 'DeepSeek V3']},
    "DEEPSEEK_REASONER": {'description': 'DeepSeek-R1 (historically served as deepseek-reasoner) - open-weight reasoning model.', 'annotations': {'node_type': 'model', 'api_model_id': 'deepseek-reasoner', 'developer': 'DeepSeek'}, 'aliases': ['DeepSeek-R1', 'DeepSeek R1']},
    "MISTRAL": {'description': 'Models developed by Mistral AI', 'annotations': {'node_type': 'developer', 'homepage': 'https://mistral.ai'}},
    "MISTRAL_LARGE": {'description': "Mistral Large - Mistral AI's flagship open-weight model family", 'annotations': {'node_type': 'family'}},
    "MISTRAL_LARGE_4_0": {'description': 'Multilingual open-weight mixture-of-experts model.', 'annotations': {'node_type': 'model', 'developer': 'Mistral AI', 'api_model_id': 'mistral-large-4-0', 'context_window': 1000000, 'source_checked': '2026-12-14'}},
    "MISTRAL_LARGE_3": {'description': 'Mistral Large 3 - state-of-the-art open-weight MoE model (41B active / 675B total parameters), 256K context, released under Apache 2.0.', 'annotations': {'node_type': 'model', 'api_model_id': 'mistral-large-3', 'developer': 'Mistral AI', 'release_date': '2025-12', 'context_window': 256000, 'license': 'Apache-2.0'}, 'aliases': ['Mistral Large 3']},
    "MOONSHOT": {'description': 'Models developed by Moonshot AI (the Kimi family)', 'annotations': {'node_type': 'developer', 'homepage': 'https://www.moonshot.ai'}},
    "KIMI": {'description': "Kimi - Moonshot AI's open-weight mixture-of-experts model family", 'annotations': {'node_type': 'family'}},
    "KIMI_K3": {'description': 'Multimodal Kimi reasoning model.', 'annotations': {'node_type': 'model', 'developer': 'Moonshot AI', 'api_model_id': 'kimi-k3', 'context_window': 1000000, 'source_checked': '2026-12-14'}},
    "KIMI_K3_1_PRO": {'description': 'Multimodal Kimi reasoning model.', 'annotations': {'node_type': 'model', 'developer': 'Moonshot AI', 'api_model_id': 'kimi-k3.1-pro', 'context_window': 1000000, 'source_checked': '2026-12-14'}},
    "KIMI_K2_6": {'description': 'Kimi K2.6 - frontier open-weight MoE coding model (32B active / 1T total parameters).', 'annotations': {'node_type': 'model', 'api_model_id': 'kimi-k2.6', 'developer': 'Moonshot AI'}, 'aliases': ['Kimi K2.6']},
    "ZAI": {'description': 'Models developed by Z.ai.', 'annotations': {'node_type': 'developer'}},
    "GLM": {'description': "Z.ai's GLM language model family.", 'annotations': {'node_type': 'family'}},
    "GLM_5_3": {'description': 'GLM-5.3 open-weight language model.', 'annotations': {'node_type': 'model', 'developer': 'Z.ai', 'api_model_id': 'glm-5.3', 'cborg_underlying_model': 'bedrock/us.zai.glm-5.3', 'max_input_tokens': 1000000, 'max_output_tokens': 128000, 'source_checked': '2026-12-14'}},
    "ALIBABA": {'description': 'Models developed by Alibaba.', 'annotations': {'node_type': 'developer'}},
    "QWEN": {'description': "Alibaba's QWEN language model family.", 'annotations': {'node_type': 'family'}},
    "QWEN3_8_2_4T_A95B": {'description': 'Qwen3.8-2.4T-A95B open-weight language model.', 'annotations': {'node_type': 'model', 'developer': 'Alibaba', 'source_checked': '2026-12-14', 'checkpoint_name': 'Qwen3.8-2.4T-A95B'}},
}

__all__ = [
    "FrontierModelEnum",
]