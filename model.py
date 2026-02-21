import asyncio
from langchain_community.chat_models import ChatLlamaCpp

MODEL = "./models/qwen2.5-coder-1.5b-instruct-q8_0.gguf"

model = ChatLlamaCpp(model_path=MODEL, n_ctx=4096, n_threads=3, n_batch=64, verbose=False)
lock = asyncio.Semaphore(1)

async def invoke(msg: str):
    async with lock:
        return await asyncio.to_thread(model.invoke, [("human", msg)])