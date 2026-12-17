"""Step 9: Sara's shop tools as an MCP server. Any MCP app can now use them: this agent, Claude Desktop, Cursor..."""
from mcp.server.fastmcp import FastMCP

import tools

mcp = FastMCP("sara-shop", log_level="WARNING")
for fn in tools.TOOL_MAP.values():
    mcp.tool()(fn)          # turn each Python function into an MCP tool

if __name__ == "__main__":
    mcp.run(transport="stdio")
