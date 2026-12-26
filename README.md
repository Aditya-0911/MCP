# MCP File Agent

Small LangGraph agent that answers questions about local files by calling MCP tools

It works by choosing the tools based on the user query then the tools run through MCP server and the loop continues till the model answers

For setup install the packages, create an .env file with your GEMINI_API_KEY in there and never commit that file

To run the agent, run python graph.py in the terminal which will automatically start the server

The 2 tools the llm uses are:
1) read_file: it reads the content of the file whose path is being provided. It currently support only .txt, .md, .py, and .json and reject other types or files larger than 200 KB.
2) list_folder: it lists all the files and subfolders in the folder for the provided path

Limitations of this agent are the tools are currently read only, there is no checkpointing or approval checks yet, it is running on the free tier api of google that has rate limits


