import asyncio
import nest_asyncio
from google.adk.agents.llm_agent import Agent
from google.adk.tools.mcp_tool.mcp_toolset import McpToolset
from google.adk.tools.mcp_tool.mcp_session_manager import StreamableHTTPConnectionParams

# Apply the patch to allow nested event loops
nest_asyncio.apply()

async def get_mcp_tools():
    """Fetches tools from the running MCP server."""
    http_params = StreamableHTTPConnectionParams(url="http://localhost:8088/mcp")
    mcp_toolset = McpToolset(connection_params=http_params)
    return await mcp_toolset.get_tools()

# Get the tools from the MCP server
mcp_tools = asyncio.run(get_mcp_tools())

root_agent = Agent(
    model='gemini-2.5-flash',
    name='root_agent',
    description="A helpful assistant that can use tools from an MCP server.",
    instruction="You are a helpful assistant. Use the available tools to answer the user's questions.",
    tools=mcp_tools,
)