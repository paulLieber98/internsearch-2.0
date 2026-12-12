import asyncio
import sys #for .executable to make client/server run on same env

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client #io streams

server_params = StdioServerParameters(
    command=sys.executable, #python
    args=["src/mcp_server.py"] #forwards it to the server
)

async def main(): #async bc of waiting for responses back and forth
    #async with = try-with-resources but asynchronously
    #stdio_client() launches server + establishes connection
    #as (read, write) : assign returned values to vars
    async with stdio_client(server_params) as (read, write):
        #ClientSession handles sending/receiving mcp messages 
        async with ClientSession(read, write) as session: #renaming object to session
            await session.initialize() #handshake: sends inital exchange between client/server(w/ logistical info) | (think of await as .join())
            print("connected")
            

#guard + run main loop
if __name__ == "__main__": 
    asyncio.run(main())