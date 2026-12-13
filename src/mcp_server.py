from mcp.server.fastmcp import FastMCP
import requests

import os
from pathlib import Path
from dotenv import *

#loading HIMALAYAS API key
project_root = Path(__file__).resolve().parent.parent #cd ..
load_dotenv(project_root / ".env")
key = os.getenv("API_KEY")

mcp = FastMCP("InternSearch") #arg = server name

#tool example for client to call
@mcp.tool() #registers the following function as a callable function for the client + makes it discoverable for client(s)
def add(a: int, b: int) -> int:
    """adds two ints together"""
    return a + b

#makes request to api everytime called
@mcp.tool()
def make_request(cursor):
    """
    makes a request to the Himilayas API. 
    takes in CURSOR param to flip to next page || pagination

    """

    r = requests.get(
        "https://himalayas.app/jobs/api", #not using the "/search" api because this one w/o is unfiltered.
        params={
            "cursor": cursor
        },
        headers = {
                "Authorization": f"Bearer {key}"
        }
    )
    return r

#starts the server
if __name__ == "__main__": #guard that ensures that we start server directly rather than another file that imports it
    mcp.run(transport="stdio") #stdio for I/O communication between server/client (think of cs180 netwokring)