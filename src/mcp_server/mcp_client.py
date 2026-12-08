# https://www.modelscope.cn/mcp/servers/@Joooook/12306-mcp

import json
from pathlib import Path
from functools import lru_cache
from langchain_mcp_adapters.client import MultiServerMCPClient

### 1、 获取 mcp_servers 客户端函数
@lru_cache(maxsize=None)
def get_mcp_client():
    # 1. 动态获取当前文件（mcp_client.py）的绝对路径
    current_dir = Path(__file__).resolve().parent
        # ⭐ 现代写法：pathlib.Path(__file__).resolve().parent 直接拿到当前文件夹
        #current_dir = Path(__file__).resolve().parent 和 Path(__file__).resolve().parents[0] 是一模一样的。
    """
    ⭐⭐⭐
    1. Path(__file__)
        获取当前文件的路径。
    2. .resolve()
        将其转换为绝对路径（自动兼容 Windows 和 Linux 的路径分隔符）。
    3. .parent
        直接获取该路径所在的“上一级文件夹”（即当前文件所在的文件夹）。
    """

    # 2. 拼出 json 文件的绝对路径 (当前文件夹下的 ticket_mcp.json)
    # ⭐ 现代写法：直接用 / 符号拼接路径，告别 os.path.join
    json_path = current_dir / "ticket_mcp.json"

    # 3. 读取 json 文件
    with open(json_path, "r", encoding="utf-8") as f:
        config = json.load(f)
        """
        config的结构是：
            {
             "mcpServers": {
                            "12306-mcp": {
                                "transport": "streamable_http",
                                "url": "https://mcp.api-inferen******mcp"
                                }
                            }
            }
        所以下面传入MultiServerMCPClient()的是"mcpServers"键对应的值来创建客户端
        """

    # 4. 创建一个客户端对象
    return MultiServerMCPClient(config["mcpServers"])

#get_mcp_client() 这个函数，从头到尾做的全是纯内存的“本地活儿”，它根本没有发起任何真实的网络请求
#所以不需要写成异步函数

if __name__ == '__main__':
    client = get_mcp_client()
    print("返回类型:", type(client))
    print("①"*20)
    print(client)
"""
⭐⭐⭐
只要一个文件夹里面装的是Python代码，并且你想让其他文件去导入它里面的模块，这个文件夹里就必须有 __init__.py。
    它的本质作用：告诉 Python 解释器：“这是一个包（Package），而不是一个普通的随手建的文件夹”
"""