import asyncio
import subprocess

async def execute(cmd: list, cwd: str | None = None):
    try:
        result = await asyncio.to_thread(
            subprocess.run,
            cmd,
            capture_output=True,
            text=True,
            cwd=cwd,
            check=True # Raises CalledProcessError if the command fails
        )
        return result.stdout
    except subprocess.CalledProcessError as e:
        return f"Error: {e.stderr}"