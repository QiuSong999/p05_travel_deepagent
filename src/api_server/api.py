import uvicorn
from fastapi import FastAPI
# 注意：确保 main_deepagent.py 里的 main 函数有 return 值，而不是只 print
from main_deepagent import main
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pathlib import Path

import webbrowser

### 1. 创建 FastAPI 实例
app = FastAPI()

### 2、 配置解决跨域问题
#allow_origins=["*"]：允许所有来源（任何 IP、任何端口的网页）来访问你的接口。
# 这是开发阶段最省事的配置。如果上生产环境，一般会把它改成具体的域名，比如 ["http://www.yourdomain.com"]。
app.add_middleware(
        CORSMiddleware,
        # 允许Cookie跨域传输
        allow_credentials=False,
        # 任何ip都可以访问
        allow_origins=["*"],
        # 允许所有的请求方式
        allow_methods=["*"],
        # 允许所有的请求头
        allow_headers=["*"]
    )

### 3、 创建调用后端主智能体的接口
@app.get("/api/query_agent/{query}")
async def query_agent(query: str):
    # 调用你原本的 main 函数
    result =  await main(query)
    return {"result": result} # 包装成 JSON 返回


### 4、创建一个获取首页面的接口
@app.get("/index")
async def get_index():
    #获取首页的路径
    travel_agent_path = Path(__file__).resolve().parents[1]
    #等价于travel_agent_path = Path(__file__).resolve().parent.parent
    #当前文件的路径的上上一路径

    #设置首页的路径
    index_path = travel_agent_path / "index.html"
    return FileResponse(
        path=str(index_path),
        status_code=200,
        media_type="text/html"
    )



if __name__ == '__main__':
    # 启动服务
    webbrowser.open("http://127.0.0.1:8000/index")  #必须放在前面
    uvicorn.run("api:app", host="0.0.0.0", port=8000, reload=True)

"""
你输入网址 -> 触发 get_index -> 浏览器拿到 index.html 并画出界面。
你在网页输入框打字并点击发送 -> 触发网页里的 fetch -> 浏览器向后端发送请求。
后端收到请求 -> 触发 query_agent -> 执行 main 函数 -> 返回结果。
网页收到结果 -> 把结果显示在聊天框里
"""