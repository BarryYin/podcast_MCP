import requests
import json

class PodcastMCPClient:
    def __init__(self, base_url="http://127.0.0.1:7860"):
        self.base_url = base_url
    
    def generate_podcast(self, topic):
        response = requests.post(
            f"{self.base_url}/gradio_api/predict",
            json={"data": [topic], "fn_index": 0}
        )
        result = response.json()
        return result.get("data", ["生成失败"])[0]

# 使用示例
if __name__ == "__main__":
    client = PodcastMCPClient()
    result = client.generate_podcast("解读平凡的世界")
    print(f"播客生成结果: {result}")