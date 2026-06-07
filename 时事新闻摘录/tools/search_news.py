import requests

# 工具1：新闻检索工具
def search_news(topic: str, count: int = 3) -> str:
    """
    调用NewsAPI免费接口，查询指定主题的最新新闻
    :param topic: 新闻关键词/领域（如：科技、体育、人工智能）
    :param count: 返回新闻数量，默认3条
    :return: 格式化的原始新闻字符串（标题+简介+链接）
    """
    # 1. 直接填写你的有效API密钥（已验证可用，删除错误的环境变量读取）
    # 获取API  https://newsapi.org/
    api_key = "传入你的api"
    base_url = "https://newsapi.org/v2/everything"

    # 2. 请求参数（关键词、排序方式、语言、数量）
    params = {
        "q": topic,
        "sortBy": "publishedAt",
        "language": "zh",
        "pageSize": count,
        "apiKey": api_key
    }

    try:
        # 3. 发送网络请求
        response = requests.get(base_url, params=params, timeout=15)
        response.raise_for_status()
        news_data = response.json()

        # 4. 校验数据是否有效
        if news_data.get("totalResults", 0) == 0:
            return f"未找到关于【{topic}】的新闻，请更换关键词重试"

        # 5. 格式化新闻数据
        news_list = []
        for idx, article in enumerate(news_data["articles"], 1):
            title = article["title"]
            description = article.get("description", "无简介")
            url = article["url"]
            news_list.append(
                f"新闻{idx}：\n标题：{title}\n简介：{description}\n链接：{url}\n"
            )

        return "\n".join(news_list)

    # 网络/API异常处理
    except requests.exceptions.RequestException as e:
        return f"新闻查询失败（网络/API错误）：{str(e)}"
    # 数据解析异常
    except (KeyError, IndexError) as e:
        return f"新闻数据解析失败：{str(e)}"
