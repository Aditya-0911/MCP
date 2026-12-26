import os
from typing import List,TypedDict, Annotated
from dotenv import load_dotenv
from langgraph.graph import StateGraph, END, START
from langgraph.graph.message import add_messages
from langchain.messages import AnyMessage, HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI
import asyncio
from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import ToolNode, tools_condition



load_dotenv()

key = os.getenv("GEMINI_API_KEY")

llm = ChatGoogleGenerativeAI(model="gemini-3.8-flash", google_api_key=key)

class State(TypedDict):
    messages: Annotated[List[AnyMessage], add_messages]

server_config = {
    "local-files": {
        "command": "python",
        "args": ["server.py"],
        "transport": "stdio",
    }
}

async def main():

    client = MultiServerMCPClient(server_config)
    tools = await client.get_tools()
    llm_with_tools = llm.bind_tools(tools)

    async def model_node(state):
        response = await llm_with_tools.ainvoke(state["messages"])
        return {"messages": [response]}

    builder = StateGraph(State)
    builder.add_node("model", model_node)
    builder.add_node("tools", ToolNode(tools))
    builder.add_edge(START, "model")
    builder.add_conditional_edges("model", tools_condition)
    builder.add_edge("tools", "model")
    graph = builder.compile()

    async for update in graph.astream(
        {"messages": [HumanMessage(content=(
            "List the files in C:\\Users\\adity\\OneDrive\\Desktop\\Codes\\AI\\MCP\\mcp_test, "
            "then read C:\\Users\\adity\\OneDrive\\Desktop\\Codes\\AI\\MCP\\mcp_test\\text.txt "
            "and tell me what it says."
        ))]},
        config={"recursion_limit": 12},
        stream_mode="updates",
    ):
        for node, value in update.items():
            for m in value["messages"]:
                print(node, type(m).__name__, "|", m.content, "| tool_calls:", getattr(m, "tool_calls", None))


if __name__ == "__main__":
    asyncio.run(main())