from langchain_openai import ChatOpenAI

model = ChatOpenAI(
    base_url="http://localhost:8080/v1",
    api_key="unused" # type: ignore
)

async def invoke(msg: str):
    result = await model.ainvoke(("human", msg))
    return result.content