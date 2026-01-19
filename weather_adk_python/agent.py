import os
from google.adk.agents.llm_agent import LlmAgent
from google.adk.tools.mcp_tool import McpToolset
from google.adk.tools.mcp_tool.mcp_session_manager import StdioConnectionParams
from mcp import StdioServerParameters

get_weather = McpToolset(
    connection_params=StdioConnectionParams(
        server_params=StdioServerParameters(
            command="node",
            args=["local/path/to/weather_mcp_adk_python/weather_mcp_server/build/index.js"], # Add the correct local path to your MCP server build
        ),
    )
)

google_maps_api_key = os.environ.get("GOOGLE_MAPS_API_KEY")
if not google_maps_api_key:
    raise ValueError("GOOGLE_MAPS_API_KEY environment variable is not set")

get_coordinates = McpToolset(
    connection_params=StdioConnectionParams(
        server_params=StdioServerParameters(
            command='npx',
            args=[
                "-y",
                "@modelcontextprotocol/server-google-maps",
            ],
            env={
                "GOOGLE_MAPS_API_KEY": google_maps_api_key
            },
        ),
    ), tool_filter=["maps_geocode"]
)

TOPIC_ARN = "arn:aws:sns:ap-southeast-2:123456789:weather"
AWS_REGION = "ap-southeast-2"
AWS_PROFILE = "personal"

publish_sns = McpToolset(
    connection_params=StdioConnectionParams(
        server_params=StdioServerParameters(
            command="uvx",
            args=["awslabs.amazon-sns-sqs-mcp-server@latest"],
            env={
                "AWS_PROFILE": AWS_PROFILE
            }
        ),
    ),
    tool_filter=["publish"],
)

root_agent = LlmAgent(
    model='gemini-2.5-flash',
    name='root_agent',
    description='A helpful assistant for finding the coordinates and telling weather in a US city/place. You analyse the weather summary and send if the user can do any outdoor activities based on the weather to SNS topic when prompted.',
    instruction=(
        "You can use 'get_coordinates' tool to get the coordinates of a US location. " 
        "Once you have the coordinates, you can pass it to 'get_weather' tool to get the weather of that US location. " 
        "Once prompted, you can use 'publish_sns' tool to send the weather summary as message or if the user can do any outdoor activities based on the weather to SNS topic."
        f"You can use ${TOPIC_ARN} to get the arn of the SNS topic which exists in ${AWS_REGION}. Do not ask the user for it." 
    ),
    tools=[get_weather, get_coordinates, publish_sns],
)
