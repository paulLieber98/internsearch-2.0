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
            await session.initialize() #handshake: sends inital exchange between client/server(w/ logistical info) | (think of await as .join() bc of waiting for server to reply)
            # print("connected")

            #stores tools info in result
            result = await session.list_tools()
            # print(f"tools: {result}")

            # OUTPUT:

            # meta = None,
            # nextCursor = None,
#           tools=[
#     Tool(
#         name='add',
#         description='adds two ints together',
#         inputSchema={
#             'properties': {
#                 'a': {'title': 'A', 'type': 'integer'},
#                 'b': {'title': 'B', 'type': 'integer'}
#             },
#             'required': ['a', 'b'],
#             'title': 'addArguments',
#             'type': 'object'
#         },
#         outputSchema={
#             'properties': {
#                 'result': {'title': 'Result', 'type': 'integer'}
#             },
#             'required': ['result'],
#             'title': 'addOutput',
#             'type': 'object'
#         }
#     )
# ]         #iterating thru each tool object
            for tool in range(0, len(result.tools)):
                #iterating thru each attribute inside the current tool
                for attribute in result.tools[tool]:
                    print(f"attribute: {attribute}\n")

            # call_tool(name, arguments)
            addition = await session.call_tool("add", {'a': 5, 'b': 3})
            # print(f"response: {addition}")
            print(f"response: {addition}") # returns : text='8' which is correct





            

#guard + run main loop
if __name__ == "__main__": 
    asyncio.run(main())