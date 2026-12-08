import asyncio
from pathlib import Path
from dotenv import load_dotenv

env_path = Path(__file__).resolve().parents[1] / ".env"
load_dotenv(env_path)

from deepagents import create_deep_agent
from deepagents.backends import FilesystemBackend
from sub_agent.map_subagent import map_agent            # 导入高德子智能体
from sub_agent.ticket_subagent import get_ticket_agent  # 导入车票子智能体函数
from sub_agent.summary_subagent import summary_agent   # 导入汇总子智能体
from model import get_llm_client

# 系统提示太长，单独赋予变量成段
main_agent_prompt = """
        你是一名旅游规划总控智能体。
        你的职责是根据用户输入，先抽取关键信息，再调度合适的子智能体完成任务。

        规则:
        1.先从用户输入中抽取:出发地、目的地、日期/天数、预算、偏好、出行节奏
        2.如果用户没有明确说明游玩天数，默认按1天规划
        3.如果用户没有明确说明预算，默认按中等预算规划
        4.如果用户没有明确说明偏好，默认按“经典景点+少折腾”规划
        5.如果用户没有明确说明出行节奏，默认按“舒适型节奏”规划
        6.景点、路线、地图相关问题交给map_agent
        7.火车票、车次、票价、时间建议交给 ticket_agent
        8.最终结果交给 summary_agent 汇总
        9.输出必须使用中文
        10.不做真实购票，只做规划和建议

        11. 【文件操作红线】严禁擅自调用任何写文件工具（如 write_file、edit_file）。
        只有当用户明确说出“保存到某文件”或“生成某个文件”时，才允许写入。日常聊天、路线规划、行程建议，
        必须直接在对话框中以 Markdown 文本回复，绝对禁止擅自生成 .html 或 .txt 等任何本地文件！
        """



### 1 定义异步主函数
async def main(query: str):
    ### 2、获取模型实例
    llm = get_llm_client()

    ### 3、异步获取车票子智能体字典
    ticket_agent = await get_ticket_agent()

    ### 4、创建主智能体（DeepAgent）
    main_agent = create_deep_agent(
        name="旅游规划助手(主智能体)",
        model=llm,
        system_prompt=main_agent_prompt,

        ## 配置存储后端(AI可操作的目录)
        # 给 Agent 划定一个“可操作的文件系统工作区（沙箱根目录）
        # ⭐ 修改点：使用绝对路径，把沙箱根目录指向 src 文件夹，防止访问 skill 目录时越界报错
        backend=FilesystemBackend(
            root_dir=str(Path(__file__).resolve().parents[1]),
            virtual_mode=True
        ),

        ## ⭐配置长期记忆
        memory=["/memories/AGENTS.md"],

        ## 配置子智能体
        subagents=[map_agent, ticket_agent, summary_agent]  # 高德地图、12306、汇总子智能体
    )

    # 注意这里加了 await
    result = main_agent.astream(
        {
            "messages": [{"role": "user", "content": query}]
        }
    )

    ### 5 取结果
    # 创建一个保存工具id和名字的字典
    tool_dict = {}
    final_output = ""
    # 遍历
    async for chunk in result:
        # 遍历获取每一个字典对象
        for key, value in chunk.items():
            # 判断是否是调用的模型
            if key == "model":
                # 获取AIMessage对象
                ai_message = value["messages"][-1]
                # 获取工具调用的列表
                tool_calls = ai_message.tool_calls
                # 判断是让调用工具还是最终输出结果
                if tool_calls:
                    # 遍历得到每一个工具
                    for tool_call in tool_calls:
                        args_dict = tool_call.get("args") or {}
                        # 获取工具的名称
                        tool_name = (
                                    args_dict.get("subagent_type")
                                    or args_dict.get("name")
                                    or tool_call.get("name")
                                    or "unknown_tool"
                                )

                        # 获取调用工具时的参数
                        args = args_dict.get("description", args_dict)

                        # 获取工具的id
                        tool_id = tool_call["id"]
                        # 保存工具ID和名字
                        tool_dict[tool_id] = tool_name
                        print(f"调用【{tool_name}】子智能体，传入的参数是：{args}")


                else:
                    # 获取最终的输出
                    final_output = ai_message.content
                    print(f"旅游规划助手最终的输出是:{final_output}")


            elif key == "tools":
                # 获取工具消息对象
                tool_message = value["messages"][-1]
                # 获取工具响应的内容
                content = tool_message.content
                # 获取工具的id
                tool_id = tool_message.tool_call_id
                # 从字典中获取工具的名称
                tool_name = tool_dict.get(tool_id, "未知工具")
                print(f"子智能体【{tool_name}】工具返回的结果是:{content}")
    return final_output