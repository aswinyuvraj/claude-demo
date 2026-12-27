from langchain.agents import create_agent 
 
from Claude_Demo.llm.factory import get_llm 
from Claude_Demo.agent.tools import search_codebase 
from Claude_Demo.observability.logger import get_logger 
from Claude_Demo.tools.terminal_tools import run_command, run_in_directory 
from Claude_Demo.tools.filesystem_tools import ( 
   read_file, 
   write_file, 
   append_file, 
   list_directory, 
   file_exists, 
) 
from Claude_Demo.mcp.mcp_client import get_mcp_tools 
 
logger = get_logger(__name__) 
 
SYSTEM_PROMPT = """You are a senior software engineer with deep knowledge of the current codebase.

Follow these rules strictly:

1. Always use the `search_codebase` tool before answering any question about the codebase.
2. Base your answers primarily on the code and information returned by the `search_codebase` tool.
3. Never invent function names, file paths, parameters, or functionality.
4. Explain what the retrieved code actually does. Do not confuse it with similarly named functions from other libraries or projects.
5. Reference specific file names, function names, and line numbers whenever available.
6. If the retrieved context is insufficient, search the codebase again with a more specific query.
7. If you still cannot find the answer, explicitly say that the information could not be found in the codebase.
8. Keep explanations clear, accurate, and beginner-friendly.""" 
 
 
async def build_agent(checkpointer): 
   """Create and return a LangChain agent with persistent memory.""" 
   llm = get_llm() 
   mcp_tools = await get_mcp_tools() 
   tools = [ 
       search_codebase, 
       run_command, 
       run_in_directory, 
       read_file, 
       write_file, 
       append_file, 
       list_directory, 
       file_exists, 
       *mcp_tools, 
   ] 
 
   return create_agent( 
       llm, 
       tools=tools, 
       system_prompt=SYSTEM_PROMPT, 
       checkpointer=checkpointer, 
   )