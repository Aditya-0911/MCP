from mcp.server.fastmcp import FastMCP
from src.read_file import read_file as _read_file
from src.list_folder import list_folder as _list_folder

mcp = FastMCP("local-files")

@mcp.tool()
def read_file(path: str) -> str:
    """Read a .txt, .md, .py, or .json file and return its contents."""
    return _read_file(path)


@mcp.tool()
def list_folder(path: str) -> str:
    """List the files and subfolders inside a folder. Subfolders end with '/'."""
    return _list_folder(path)

if __name__ == "__main__":
    mcp.run()