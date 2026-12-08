from mcp_server.mcp_client import get_mcp_client
#从mcp_server/mcp_client.py文件中导入

ticket_agent_prompt = """
你只负责车次查询、票价分析、直达/中转建议。
规则:
1.只要用户已经给出出发地、目的地、出行日期中的关键信息，就优先调用12306相关工具查询
2.如果缺少出行日期，先调用当前日期工具，再按"近期出行"给出默认规划
3.如果缺少出发地，不要直接停止，先给出"待补充出发地后可精确查票"的说明
4.如预算敏感，优先给出低价方案；如时间敏感，优先给出省时方案
5.不做真实购票，只做查询与建议
6.输出必须包含:票务状态、推荐方案、预算提示、还需补充的信息
"""

### 1、创建车票子智能体的函数
async def get_ticket_agent():

    ### 2、 调用创建mcp_servers 客户端的函数
    mcp_client = get_mcp_client()   #从mcp_server/mcp_client.py文件中导入
        #函数返回的是一个MultiServerMCPClient 类的实例对象

    ### 3、 从上面的MultiServerMCPClient对象中获取MCP 服务里提供的“工具”列表
    tools = await mcp_client.get_tools()
    """
    print(tools)输出的内容结构如下：
        [
          StructuredTool(name='maps_weather', description='...', args_schema={...}),
          StructuredTool(name='maps_direction_driving', description='...', args_schema={...}),
          # ... 其他工具(项目中只有一个工具吗)
        ]
    """

    ### 4、 创建子智能体
    ticket_agent = {
            "name": "车票子智能体",
            "description": "负责12306车次查询、票价分析、出发时间建议",
            "system_prompt": ticket_agent_prompt,
            "tools": tools  ##五角星tools本来就是列表了
        }
    return ticket_agent
"""
mcp_client.get_tools() 这个操作，不是简单地在内存里拿个列表。MCP（Model Context Protocol）客户端在获取工具列表时，
底层往往需要和 MCP 服务端建立连接、发送网络请求、等待服务端把工具清单传回来。
这是一个典型的网络 I/O 操作。如果你把它写成普通同步函数（def），在这个等待过程中，整个 FastAPI 服务器就会被卡死，其他用户的请求全部得排队。
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
get_llm_client()：只是在内存里把 API Key、URL 拼装成一个 ChatOpenAI 对象，没走网络，所以是 def。
get_ticket_agent()：需要去 MCP 服务端“进货”（拉取工具列表），走了网络，要等，所以必须是 async def。

"""

