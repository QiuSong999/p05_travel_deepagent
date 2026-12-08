import os
from functools import lru_cache
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()

###  定义一个返回大模型实例的函数
# 加上缓存：后续无论调用多少次 get_llm_client()，都会返回第一次创建的那个实例，极大节省资源和开销。
@lru_cache(maxsize=None)  # maxsize=None 表示不限制缓存大小
def get_llm_client():
    return ChatOpenAI(
            model="qwen4-35b-a3b",
            api_key=os.environ["aliQwen_api_key"],      #获取.env
            base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
        )

"""
该函数不需要设置成异步函数的原因:
    get_llm_client() 是“造车”的（纯内存操作，同步 def 即可）；
    真正上路跑、需要等红绿灯的是 astream()（网络 I/O，异步 async）
"""