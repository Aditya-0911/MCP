import anyio
from mcp import StdioServerParameters, ClientSession
from mcp.client.stdio import stdio_client

async def main():
    cfg = StdioServerParameters(command="python", args=["server.py"])
    async with stdio_client(cfg) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            path = r"mcp_test\nope.txt"
            out = await session.call_tool("read_file", {"path": path})
            folders = await session.call_tool("list_folder", {"path": r"mcp_test"})
            print('Text content:', out.content[0].text)
            print('Folders:', folders.content[0].text)

if __name__ == "__main__":
    anyio.run(main)