import requests
from dotenv import load_dotenv
import os

# 加载环境变量（读取NewsAPI密钥）
load_dotenv()

def summarize_text(content: str) -> str:
    """
    调用本地Ollama + Qwen2.5模型，对长文本进行精简摘要
    :param content: 需要摘要的新闻原文
    :return: 50字以内的精简新闻摘要
    """
    # 本地Ollama默认接口地址
    ollama_url = "http://localhost:11435/api/generate"

    # 模型请求参数
    data = {
        "model": "qwen2.5:1.5b",  # 你拉取的本地模型
        "prompt": f"请将以下新闻精简为200字以内的摘要，保留核心信息：\n{content}",
        "stream": False  # 关闭流式输出，直接返回完整结果
    }

    try:
        # 调用本地大模型
        response = requests.post(ollama_url, json=data, timeout=30)
        response.raise_for_status()

        # 提取模型返回的摘要结果
        summary = response.json()["response"].strip()
        return f"新闻摘要：{summary}"

    # 本地模型调用异常
    except requests.exceptions.RequestException as e:
        return "摘要失败：请检查Ollama是否启动，模型是否拉取成功"
    except KeyError as e:
        return "摘要失败：模型返回格式异常"