#https://www.modelscope.cn/mcp/servers/@Joooook/12306-mcp


import json
import os
from functools import lru_cache
from langchain_mcp_adapters.client import MultiServerMCPClient



### 1、 获取 mcp_servers 客户端函数
@lru_cache(maxsize=None)
def get_mcp_client():
    # 1. 动态获取当前文件（mcp_client.py）的绝对路径
    current_dir = os.path.dirname(os.path.abspath(__file__))

    # 2. 拼出 json 文件的绝对路径 (当前文件夹下的 ticket_mcp.json)
    json_path = os.path.join(current_dir, "ticket_mcp.json")

    # 3. 读取 json 文件
    with open(json_path, "r", encoding="utf-8") as f:
        config = json.load(f)

    # 4. 提取里面的 mcpServers 字典
    # 你的 json 里写的是 "type": "streamable_http"，底层会自动识别
    return MultiServerMCPClient(config["mcpServers"])

"""
⭐⭐⭐
只要一个文件夹里面装的是Python代码，并且你想让其他文件去导入它里面的模块，这个文件夹里就必须有 __init__.py。
    它的本质作用：告诉 Python 解释器：“这是一个包（Package），而不是一个普通的随手建的文件夹”
"""