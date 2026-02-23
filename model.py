import asyncio
from langchain_openai import ChatOpenAI

model = ChatOpenAI(
    base_url="http://localhost:8080/v1",
    api_key="unused" # type: ignore
)

async def invoke(msg: str):
    return await asyncio.to_thread(model.invoke, [("human", msg)])