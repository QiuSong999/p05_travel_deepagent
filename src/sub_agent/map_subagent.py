from pathlib import Path
import os
from dotenv import load_dotenv

# ⭐ 加载项目根目录下的 .env 文件（确保高德 Key 能被读取到）
env_path = Path(__file__).resolve().parents[2] / ".env"
load_dotenv(env_path)

# 系统提示词太长，单独赋予变量成段
map_agent_prompt = """
    你是一名地图规划助手。
    你只负责景点搜索、路线分析、地图生成。

    规则:
    1.优先筛选3到5个最值得推荐的景点
    2.输出时说明推荐理由
    3.如果可以生成高德个人地图，优先生成
    4.不要输出冗长原始 P0I数据
    """

SKILL_DIR = Path(__file__).resolve().parents[1] / "skill"

### 1、定义子智能体 (字典形式创建子智能体)
map_agent = {
    "name": "地图子智能体",
    "description": "负责景点推荐、路线分析、地图生成",
    "system_prompt": map_agent_prompt,
    # ⭐⭐⭐ 配置技能
    "skills": [str(SKILL_DIR)]  # 上传skills的路径
}