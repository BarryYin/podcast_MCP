import gradio as gr
import http.client
import json
import ssl
import re
import requests
import os
from datetime import datetime

def generate_podcast(topic: str) -> str:
    """
    生成播客音频文件。
    
    Args:
        topic: 播客主题或内容描述。
        
    Returns:
        生成的音频文件路径。
    """
    headers = {
        "Content-Type": "application/json",
        "Accept": "text/event-stream",
        "Authorization": "Bearer f2d4b9650c13355fc8286ac3fc34bf6e:NzRkOWNlZDUzZThjMDI5NzI0N2EyMGRh",
    }

    data = {
        "flow_id": "7362488342038495234",
        "uid": "123",
        "parameters": {"AGENT_USER_INPUT": topic},
        "ext": {"bot_id": "adjfidjf", "caller": "workflow"},
        "stream": False,
    }
    payload = json.dumps(data)

    try:
        conn = http.client.HTTPSConnection("xingchen-api.xf-yun.com", timeout=120)
        conn.request(
            "POST", "/workflow/v1/chat/completions", payload, headers, encode_chunked=True
        )
        res = conn.getresponse()
        response_data = res.read().decode("utf-8")
        conn.close()

        response_json = json.loads(response_data)
        html_content = response_json.get("choices", [{}])[0].get("delta", {}).get("content", "")

        if not html_content:
            return "错误：无法从API响应中找到音频内容"

        match = re.search(r'src="([^"]+)"', html_content)
        if not match:
            return "错误：无法从HTML内容中找到音频URL"

        audio_url = match.group(1)
        
        audio_response = requests.get(audio_url)
        audio_response.raise_for_status()

        output_dir = "podcast_audio"
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        file_name = f"podcast_{timestamp}.mp3"
        file_path = os.path.join(output_dir, file_name)

        with open(file_path, 'wb') as f:
            f.write(audio_response.content)

        return f"播客生成成功：{os.path.abspath(file_path)}"

    except Exception as e:
        return f"生成播客时发生错误：{e}"

demo = gr.Interface(
    fn=generate_podcast,
    inputs="text",
    outputs="text",
    title="播客生成器",
    description="输入主题生成播客音频文件"
)

demo.launch(mcp_server=True)