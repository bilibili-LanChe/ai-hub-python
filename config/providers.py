"""
渠道配置 —— 从环境变量加载所有模型渠道，组装成 LiteLLM Router model_list。
新增渠道只需在 .env 里加对应变量，无需改代码。
"""
import os
from typing import Any

from dotenv import load_dotenv

load_dotenv()


def _build_model_list() -> list[dict[str, Any]]:
    """动态构建 LiteLLM Router 所需的 model_list。"""
    entries: list[dict[str, Any]] = []

    # ── 各渠道定义 ──────────────────────────────────────────────────────────
    # 格式：(对外模型名, litellm model 字符串, base_url 环境变量, api_key 环境变量, 优先级)
    channel_defs: list[tuple[str, str, str, str, int]] = [
        # ChatGPT 官方
        ("gpt-4o",       "openai/gpt-4o",            "OPENAI_API_BASE",   "OPENAI_API_KEY",   1),
        ("gpt-4o-mini",  "openai/gpt-4o-mini",        "OPENAI_API_BASE",   "OPENAI_API_KEY",   1),
        # DeepSeek 官方
        ("deepseek-chat","openai/deepseek-chat",       "DEEPSEEK_API_BASE", "DEEPSEEK_API_KEY", 1),
        ("deepseek-r1",  "openai/deepseek-reasoner",   "DEEPSEEK_API_BASE", "DEEPSEEK_API_KEY", 1),
        # 豆包官方
        ("doubao-pro",   "openai/doubao-pro-4k",       "DOUBAO_API_BASE",   "DOUBAO_API_KEY",   1),
        # 中转站 01 —— 覆盖 gpt-4o / deepseek（优先级低于官方，官方挂了自动切）
        ("gpt-4o",       "openai/gpt-4o",            "RELAY_01_API_BASE", "RELAY_01_API_KEY", 2),
        ("deepseek-chat","openai/deepseek-chat",       "RELAY_01_API_BASE", "RELAY_01_API_KEY", 2),
        # 中转站 02
        ("gpt-4o",       "openai/gpt-4o",            "RELAY_02_API_BASE", "RELAY_02_API_KEY", 3),
    ]

    for model_name, litellm_model, base_env, key_env, priority in channel_defs:
        base_url = os.getenv(base_env)
        api_key  = os.getenv(key_env)
        if not base_url or not api_key:
            continue  # 未配置则跳过
        entries.append({
            "model_name": model_name,
            "litellm_params": {
                "model":    litellm_model,
                "api_base": base_url,
                "api_key":  api_key,
            },
            "priority": priority,
        })

    return entries


MODEL_LIST = _build_model_list()
