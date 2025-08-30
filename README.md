---
# 详细文档见https://modelscope.cn/docs/%E5%88%9B%E7%A9%BA%E9%97%B4%E5%8D%A1%E7%89%87
domain: #领域：cv/nlp/audio/multi-modal/AutoML
# - cv
tags: #自定义标签
-
datasets: #关联数据集
  evaluation:
  #- iic/ICDAR13_HCTR_Dataset
  test:
  #- iic/MTWI
  train:
  #- iic/SIBR
models: #关联模型
#- iic/ofa_ocr-recognition_general_base_zh

## 启动文件(若SDK为Gradio/Streamlit，默认为app.py, 若为Static HTML, 默认为index.html)
# deployspec:
#   entry_file: app.py
license: Apache License 2.0
---

# 播客生成 MCP 服务器

基于 Gradio 的播客生成 MCP (Model Context Protocol) 服务器，可以根据输入主题生成播客音频文件。

## 安装

```bash
pip install -r requirements.txt
```

## 启动服务器

```bash
python podcast_mcp.py
```

服务器启动后会显示：
```
MCP server (using SSE) running at: http://127.0.0.1:7860/gradio_api/mcp/sse
```

## 使用方法

### 1. 网页界面
直接访问 `http://127.0.0.1:7860` 在网页界面输入主题生成播客。

### 2. MCP 客户端调用
连接到 MCP 服务器端点：`http://127.0.0.1:7860/gradio_api/mcp/sse`

调用工具：
- 工具名：`generate_podcast`
- 参数：`{"topic": "你的播客主题"}`

### 3. 示例主题
- "解读《平凡的世界》"
- "张爱玲文学赏析"
- "尘埃落定解读"

## 输出
生成的播客音频文件会保存在 `podcast_audio/` 目录下，文件名格式为 `podcast_YYYYMMDD_HHMMSS.mp3`。

## 注意事项
- 确保网络连接正常
- 生成过程可能需要几分钟时间
- 音频文件会自动保存到本地

#### Clone with HTTP
```bash
 git clone https://www.modelscope.cn/studios/walicook/MCP_Agent_Challenge_podcast_MCP.git
```
