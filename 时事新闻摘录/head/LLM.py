import requests

class OllamaClient:
    """
    原生 Ollama API 客户端，更稳定，适合本地调用
    """
    def __init__(self, model: str):
        self.model = model
        self.base_url = "http://localhost:11435/api/generate"  # 原生接口，端口11435

    def generate(self, prompt: str, system_prompt: str) -> str:
        print("正在调用本地大语言模型(Qwen2.5)生成回答...")
        try:
            full_prompt = f"{system_prompt}\n\n对话历史：{prompt}"
            data = {
                "model": self.model,
                "prompt": full_prompt,
                "stream": False,
                "options": {
                    "temperature": 0.1,  # 降低随机性，保证格式稳定
                    "num_ctx": 4096      # 上下文窗口，适配小模型
                }
            }
            response = requests.post(self.base_url, json=data, timeout=120)  # 延长超时到120秒
            response.raise_for_status()
            result = response.json()
            answer = result["response"].strip()
            print("本地大语言模型响应成功")
            return answer
        except requests.exceptions.RequestException as e:
            print(f"调用本地大语言模型时发生错误: {e}")
            return "抱歉，无法生成回答。"
        except KeyError as e:
            print(f"解析模型返回结果时发生错误: {e}")
            return "抱歉，无法生成回答。"