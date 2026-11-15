# P05 Travel DeepAgent 旅游智能体

## 一、项目简介

本项目基于 DeepAgents 构建一个 AI 旅游规划助手。

用户可以通过自然语言描述旅游需求，由主 Agent 理解用户意图、分析任务并制定执行计划，再协调多个 SubAgent 完成车票信息查询、旅游地点搜索、路线规划和旅游方案整理。

项目整合了高德地图 LBS Skill 和 12306 MCP 服务，实现多 Agent 协作。

同时，项目使用 FastAPI 提供后端服务，并通过 HTML 和 JavaScript 实现 Web 聊天交互页面。

## 二、技术栈

- Python 3.12
- DeepAgents
- LangChain
- LangGraph
- MCP（Model Context Protocol）
- LangChain MCP Adapters
- FastAPI
- 高德地图 LBS API
- Node.js
- Axios
- HTML
- JavaScript

## 三、核心功能

### 1. 主 Agent：旅游任务规划

使用 DeepAgents 构建主 Agent，负责：

- 接收并理解用户的旅游需求。
- 分析任务并制定执行计划。
- 根据任务需要调用不同的 SubAgent。
- 协调多个 SubAgent 完成不同的旅游任务。
- 汇总各个 SubAgent 返回的信息。
- 生成完整的旅游规划方案。

### 2. SubAgent：多智能体协作

项目将不同旅游任务拆分给专门的 SubAgent。

**Ticket SubAgent（车票查询智能体）**

- 通过 MCP 接入 12306 相关服务。
- 查询火车票相关信息。
- 使用 LangChain MCP Adapters 连接 MCP 服务。

**Map SubAgent（地图智能体）**

- 调用高德地图 LBS Skill。
- 搜索旅游地点及周边 POI。
- 查询地点之间的路线信息。
- 为旅游规划提供地图和路线数据。

**Summary SubAgent（方案整理智能体）**

- 整理主 Agent 和其他 SubAgent 返回的信息。
- 汇总旅游行程及相关信息。
- 生成结构化的旅游方案。

### 3. 高德地图 LBS Skill

使用 Node.js 和 Axios 封装高德地图相关能力。

主要功能包括：

- POI 地点搜索。
- 路线规划。
- 旅游规划辅助查询。

通过 Skill 将外部地图服务能力提供给 Agent 使用。

### 4. MCP 服务集成

通过 MCP（Model Context Protocol）连接外部工具服务。

项目使用 12306 MCP 服务获取车票相关信息，使 Agent 能够调用外部服务完成旅游任务。

本项目实现的是车票信息查询，不包含实际购票支付功能。

### 5. 记忆模块

项目包含 `memories` 目录，用于存放项目中的记忆相关模块。

### 6. FastAPI 后端与 Web 交互

- 使用 FastAPI 提供后端服务。
- 使用 HTML 页面提供 Web 聊天交互界面。
- 用户可以通过自然语言输入旅游需求。
- 后端调用主 Agent 执行旅游规划任务，并返回结果。

## 四、项目结构

```text
p05_travel_deepagent/
│
├── src/
│   ├── api_server/
│   │   └── api.py
│   │
│   ├── mcp_server/
│   │   └── mcp_client.py
│   │
│   ├── memories/
│   │
│   ├── skill/
│   │   └── amap-lbs-skill/
│   │       ├── index.js
│   │       ├── package.json
│   │       └── scripts/
│   │           ├── poi-search.js
│   │           ├── route-planning.js
│   │           └── travel-planner.js
│   │
│   ├── sub_agent/
│   │   ├── ticket_subagent.py
│   │   ├── map_subagent.py
│   │   └── summary_subagent.py
│   │
│   ├── __init__.py
│   ├── index.html
│   ├── main_deepagent.py
│   └── model.py
│
├── .env
├── .gitignore
└── README.md
```

说明：

- `ticket_mcp.json` 是本地 MCP 服务配置文件，位于 `src/mcp_server/` 目录下。
- `.env` 和 `ticket_mcp.json` 包含本地配置信息，不应上传到公开 GitHub 仓库。
- `venv` 是 Python 虚拟环境目录，不纳入项目代码结构。

## 五、运行环境与配置

### 1. 运行环境

- Python 3.12
- Node.js
- 可用的大模型 API
- 高德地图 API Key
- 12306 MCP 服务连接配置

### 2. 环境变量配置

在项目根目录创建 `.env` 文件，根据项目代码中的配置填写大模型 API Key、高德地图 API Key 等信息。

注意：不要将真实 API Key 上传到公开 GitHub 仓库。

### 3. MCP 服务配置

在以下目录准备 `ticket_mcp.json`：

```text
src/mcp_server/ticket_mcp.json
```

该文件用于配置 12306 MCP 服务的连接信息。

根据实际 MCP 服务信息填写配置，并确保 MCP 客户端能够正常连接服务。

注意：`ticket_mcp.json` 属于本地配置文件，不上传到公开 GitHub 仓库。

### 4. 高德地图 Skill 配置

高德地图 Skill 位于：

```text
src/skill/amap-lbs-skill/
```

根据 `package.json` 安装 Node.js 依赖，并确保高德地图 API Key 已正确配置。

### 5. 启动项目

使用 PyCharm 打开项目，根据项目依赖和配置完成环境准备。

运行入口：

```text
src/main_deepagent.py
```

具体启动参数、服务端口及访问地址以项目代码中的配置为准。

## 六、项目核心流程

```text
用户输入旅游需求
        |
        v
   主 Agent 分析任务
        |
        v
   制定旅游规划计划
        |
        v
   调用对应 SubAgent
        |
        +----------------------+
        |          |           |
        v          v           v
 Ticket Agent  Map Agent  Summary Agent
        |          |           |
        v          v           v
  12306 MCP   高德地图Skill  整理旅游信息
        |          |           |
        +----------+-----------+
                   |
                   v
             主 Agent 汇总
                   |
                   v
             返回旅游方案
```

## 七、项目收获

通过本项目，掌握了：

1. DeepAgents 的基本使用及主 Agent 任务规划机制。
2. 多 Agent 协作模式及 SubAgent 的任务拆分。
3. MCP 协议及外部 MCP 服务接入。
4. 使用 LangChain MCP Adapters 连接 MCP 服务。
5. 使用 Node.js 开发高德地图 LBS Skill。
6. Agent 调用外部地图工具完成 POI 搜索和路线规划。
7. 使用 FastAPI 封装 Agent 后端服务。
8. 将大模型、外部工具和多智能体协作整合到实际旅游规划场景中。

## 八、项目地址

GitHub：https://github.com/QiuSong999/p05_travel_deepagent