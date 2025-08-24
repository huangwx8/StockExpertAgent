import requests
from config.agent_config import agent_config

# 动态构建服务地址
SENTIMENT_SERVICE_URL = f"http://{agent_config.get('sentiment_expert', {}).get('host')}:{agent_config.get('sentiment_expert', {}).get('port')}/analyze-sentiment"
TECH_SERVICE_URL = f"http://{agent_config.get('tech_expert', {}).get('host')}:{agent_config.get('tech_expert', {}).get('port')}/analyze-technical"
FUNDAMENTAL_SERVICE_URL = f"http://{agent_config.get('fundamental_expert', {}).get('host')}:{agent_config.get('fundamental_expert', {}).get('port')}/analyze-fundamental"
COORDINATOR_SERVICE_URL = f"http://{agent_config.get('coordinator', {}).get('host')}:{agent_config.get('coordinator', {}).get('port')}/generate-report"


def send_post_request(url, data=None):
    """
    发送 POST 请求
    :param url: 请求的 URL
    :param data: 请求体数据（字典）
    :return: 响应数据（JSON 格式）
    """
    try:
        response = requests.post(url, json=data)
        response.raise_for_status()  # 检查请求是否成功
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"POST 请求失败: {e}")
        return None


def do_analyze_technical(query):
    tech_response = send_post_request(f"{TECH_SERVICE_URL}", data={"query": query})
    if tech_response and tech_response.get("status") == "success":
        return tech_response.get("result")
    return str(tech_response)


def do_analyze_sentiment(query):
    sentiment_response = send_post_request(f"{SENTIMENT_SERVICE_URL}", data={"query": query})
    if sentiment_response and sentiment_response.get("status") == "success":
        return sentiment_response.get("result")
    return str(sentiment_response)


def do_analyze_fundamental(query):
    fundamental_response = send_post_request(f"{FUNDAMENTAL_SERVICE_URL}", data={"query": query})
    if fundamental_response and fundamental_response.get("status") == "success":
        return fundamental_response.get("result")
    return str(fundamental_response)


def do_generate_report(query):
    coordinator_response = send_post_request(f"{COORDINATOR_SERVICE_URL}", data={"query": query})
    if coordinator_response and coordinator_response.get("status") == "success":
        return coordinator_response.get("result")
    return str(coordinator_response)
