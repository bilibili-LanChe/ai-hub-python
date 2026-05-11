"""
LiteLLM Router 单例 —— 全局共享，支持故障转移 + 负载均衡。
"""
from litellm import Router

from config.providers import MODEL_LIST

llm_router = Router(
    model_list=MODEL_LIST,
    # 同一模型有多个渠道时按 priority 排序，高优先，失败自动切下一个
    routing_strategy="priority-based",
    # 单渠道连续失败 3 次后熔断 60 秒
    num_retries=2,
    retry_after=1,
    allowed_fails=3,
    cooldown_time=60,
)
