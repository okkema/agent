import asyncio

async def execute(cmd: list, cwd: str | None = None):
    chunks = []
    async for line in stream(cmd, cwd):
        chunks.append(line)
    
    return "".join(chunks)

async def stream(cmd: list, cwd: str | None = None):
    process = await asyncio.create_subprocess_exec(
        *cmd,
        stdout=asyncio.subprocess.PIPE,
        stderr=asyncio.subprocess.PIPE,
        cwd=cwd
    )
    while True:
        line = await process.stdout.readline() # type: ignore
        if not line:
            break
        yield line.decode("utf-8", errors="replace")
    error = await process.stderr.read() # type: ignore
    if error:
        yield error
    await process.wait()