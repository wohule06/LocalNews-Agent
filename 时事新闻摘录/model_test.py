"""
用户ollama连通性测试
"""
import requests
# 测试Ollama服务是否可达
response = requests.get("http://localhost:11435/")
print("Ollama服务状态:", response.status_code)  # 输出200=服务正常