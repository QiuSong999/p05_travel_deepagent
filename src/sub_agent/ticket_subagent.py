
import asyncio
from mcp_server.mcp_client import get_mcp_client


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

async def get_ticket_agent():
    # 获取 MCP 客户端和对应的工具
    mcp_client = get_mcp_client()
    # 如果你的 mcp_client 需要获取工具，可以通过其提供的方法拿到工具列表
    tools = await mcp_client.get_tools()

    ## 创建子智能体
    ticket_agent = {
            "name": "车票子智能体",
            "description": "负责12306车次查询、票价分析、出发时间建议",
            "system_prompt": ticket_agent_prompt,
            "tools": tools  #tools本来就是列表了
        }
    return ticket_agent

    # 调用函数获取返回结果
ticket_agent = asyncio.run(get_ticket_agent())