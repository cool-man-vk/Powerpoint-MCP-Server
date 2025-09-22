import json
import os 

from google.adk.agents import LlmAgent
from google.adk.tools.mcp_tool.mcp_toolset import MCPToolset
from google.adk.tools.mcp_tool.mcp_session_manager import StdioConnectionParams
from mcp import StdioServerParameters

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

if not GOOGLE_API_KEY:
    raise ValueError("GOOGLE_API_KEY environment variable is not set.")


root_agent = LlmAgent(
    name = "powerpoint_mcp_agent",
    model="gemini-2.5-flash",
    instruction="""
            You are an AI agent that can interact with Microsoft PowerPoint files using a specialized toolset. You can perform various operations such as creating, editing, and formatting slides, adding text and images, and manipulating slide layouts.
    """,
    tools=[
        MCPToolset(
            connection_params=StdioConnectionParams(
                server_params=StdioServerParameters(
                    command="python",
                    args=["D:\dev\mcp-adks\powerpoint-adk-mcp\ppt-mcp\main_server.py"],
                )
            )
        ),
    ],
)