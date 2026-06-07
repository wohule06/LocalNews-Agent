import requests

# 直接使用你提供的API密钥（无需任何配置文件）
API_KEY = "1fd3a3a779074ac0b76c6c9db1ce2e20"

# 新闻API请求地址
url = "https://newsapi.org/v2/everything"

# 请求参数
params = {
    "q": "人工智能",
    "apiKey": API_KEY,
    "language": "zh",
    "pageSize": 1
}

try:
    # 发送请求
    response = requests.get(url, params=params, timeout=10)
    # 打印状态码
    print(f"请求状态码: {response.status_code}")
    # 打印返回结果
    print(f"API返回内容: {response.json()}")

except Exception as e:
    # 捕获异常
    print(f"请求失败: {str(e)}")