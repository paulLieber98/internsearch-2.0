from mcp.server.fastmcp import FastMCP

mcp = FastMCP("InternSearch") #arg = server name

#tool example for client to call
@mcp.tool() #registers the following function as a callable function for the client + makes it discoverable for client(s)
def add(a: int, b: int) -> int:
    """adds two ints together"""
    return a + b

# @mcp.tool()
# def hello(name: object) -> object:
#     """greets name"""
#     return f"hi {name}"

#starts the server
if __name__ == "__main__": #guard that ensures that we start server directly rather than another file that imports it
    mcp.run(transport="stdio") #stdio for I/O communication between server/client (think of cs180 netwokring)