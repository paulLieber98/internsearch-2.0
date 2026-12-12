import asyncio
import sys #for .executable to make client/server run on same env

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client #io streams

server_params = StdioServerParameters(
    command=sys.executable, #python
    args=["src/mcp_server.py"] #forwards it to the server
)