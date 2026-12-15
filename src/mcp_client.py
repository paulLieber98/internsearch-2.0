import asyncio
import sys #for .executable to make client/server run on same env

import json



from openai import AsyncOpenAI

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client #io streams

from dotenv import load_dotenv
load_dotenv()


server_params = StdioServerParameters(
    command=sys.executable, #python
    args=["src/mcp_server.py"] #forwards it to the server
)

llm = AsyncOpenAI()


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

            #dynamic tool discovery for the llm
            tools_for_llm = []
            for tool in result.tools:
                tools_for_llm.append({
                    "type": "function",
                    "name": tool.name,
                    "description": tool.description,
                    "parameters": tool.inputSchema,
                    "strict": False #so we can use our own inputSchema rather than modifying it to satisfy openai's requirements
                })

            #prompt user and give user response to llm
            user_prompt = input("what internships are u looking for:\n")
            llm_response = await llm.responses.create(
                model="gpt-4.1-mini",
                input=user_prompt,
                tools=tools_for_llm
            )


            # print(llm_response.output)


            # OUTPUT w/ example function called "add":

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
            # for tool in range(0, len(result.tools)):
            #     #iterating thru each attribute inside the current tool
            #     for attribute in result.tools[tool]:
            #         print(f"attribute: {attribute}")

            # call_tool(name, arguments)
            # addition = await session.call_tool("add", {'a': 5, 'b': 3})
            # # print(f"response: {addition}")
            # print(f"response: {addition}") # returns : text='8' which is correct

            #storing and interpreting outputs from tools called
        

            tool_outputs = []

            for tool in llm_response.output:
                #if the tool is a function
                if tool.type == "function_call":

                    tool_name = tool.name
                    tool_arguments = json.loads(tool.arguments)

                    print(f"tool used: {tool_name}")
                    print(f"arguments: {tool_arguments}")

                    tool_response = await session.call_tool(
                        tool_name,
                        tool_arguments
                    )

                    print(f"error: {tool_response.isError}")

                    tool_outputs.append({
                        "type": "function_call_output",
                        "call_id": tool.call_id,
                        "output": tool_response.content[0].text
                    })

            if len(tool_outputs) > 0:

                final_llm_response = await llm.responses.create(
                    model="gpt-4.1-mini",
                    previous_response_id=llm_response.id,
                    input=tool_outputs
                )

                print(final_llm_response.output_text)  #.output_text = equivalent to .output[0].content[0].text)

            else:
                print(llm_response.output_text) 



            # himalayas_response = await session.call_tool("search_himalayas", {"query": "data", "employment_type": "Intern"}) #default to None
            
            # print(f"isError: {himalayas_response.isError}")
            # print(f"structuedContent: {himalayas_response.structuredContent}")
            # print(f"content: {himalayas_response.content}")
            
            # himalayas_json = json.loads(himalayas_response.content[0].text) #.text accesses text attribute 
            
            # print(himalayas_json.keys()) #dict_keys(['comments', 'updatedAt', 'offset', 'limit', 'totalCount', 'nextCursor', 'jobs'])
            # print(len(himalayas_json['jobs'])) #20 jobs per page

            #loops thru each listing on current page and prints title, company name, employment type, and application url
            # for i, job in enumerate(himalayas_json['jobs']):
            #     print(f"job {i + 1}:")
            #     print(f"title: {job['title']}")
            #     print(f"company: {job['companyName']}")
            #     print(f"employment type: {job['employmentType']}")
            #     print(f"application url: {job['applicationLink']}\n")





            

#guard + run main loop
if __name__ == "__main__": 
    asyncio.run(main())