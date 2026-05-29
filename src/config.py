"""
配置管理 - 支持多LLM Provider
"""

import os
from dataclasses import dataclass
from pathlib import Path


def _load_env() -> None:
    """轻量级.env加载（避免引入额外依赖）"""
    env_path = Path(__file__).parent.parent / ".env"
    if not env_path.exists():
        return
    for line in env_path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, value = line.partition("=")
        os.environ.setdefault(key.strip(), value.strip())


_load_env()


@dataclass
class Config:
    """全局配置"""
    
    # LLM Provider: anthropic / openai
    provider: str = os.getenv("LLM_PROVIDER", "anthropic")
    
    # Anthropic配置
    api_key: str = os.getenv("ANTHROPIC_API_KEY", "")
    model: str = os.getenv("MODEL", "claude-sonnet-4-5")
    
    # 业务配置
    default_target_role: str = "AI产品经理"
    
    # 性能配置
    max_tokens: int = 2500
    diagnose_temperature: float = 0.3  # 诊断求稳定
    rewrite_temperature: float = 0.7   # 改写求创意
    
    # 成本控制
    enable_cache: bool = True
    
    def __post_init__(self):
        if not self.api_key:
            print("⚠️  警告: 未配置API Key。请在.env文件中设置ANTHROPIC_API_KEY")
