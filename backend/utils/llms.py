from langchain_openai import ChatOpenAI
from typing import Optional


def _setup_vision_model_client() -> ChatOpenAI:
    """
    设置支持视觉的模型客户端（用于图像分析）
    使用 Qwen-VL 模型
    """
    return ChatOpenAI(
        model="qwen-vl-max-1119",
        api_key="＊＊＊＊",
        base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
        temperature=0.7,
        streaming=True,
    )


def _setup_text_model_client() -> ChatOpenAI:
    """
    设置文本模型客户端（用于文本处理）
    使用 Qwen-Max 模型
    """
    return ChatOpenAI(
        model="qwen-max",
        api_key="＊＊＊＊",
        base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
        temperature=0.7,
        streaming=True,
    )


# 创建模型客户端实例
model_client = _setup_vision_model_client()  # 支持视觉的模型（原 model_client）
deepseek_model_client = _setup_text_model_client()  # 文本模型（原 deepseek_model_client）
