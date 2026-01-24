This sample is a part of this article: [Extending MCP Agents with the AWS MCP Server: Why Python ADK Shines?!](https://medium.com/@LoveeJain/extending-mcp-agents-with-the-aws-mcp-server-why-python-adk-shines-c2d500375d50) which is a follow up of [Part 1: Chaining MCP Servers with Gemini ADK - The TypeScript Story!](https://medium.com/@LoveeJain/chaining-mcp-servers-with-gemini-adk-the-typescript-story-425a380407fe).
We are demonstrating how to chain multiple MCP (Model Context Protocol) servers using the Google Agent Development Kit (ADK) including an **AWS MCP Server**.

We have created a local weather forecast MCP server that needs latitude and longitude of a place for the forecast. We get those coordinates using the Google Maps MCP server - thus showcasing how ADK (the MCP client) is enabling these calls and chaining them together. 
Next, we use [AWS SNS-SQS MCP Server](https://awslabs.github.io/mcp/servers/amazon-sns-sqs-mcp-server) to publish the weather summary (and if it is a good day to go out) to an SNS Topic which we have subscribed to our email. 

Since, creation of topic and subscription is manual, this repo only consists of how to use the three different MCP servers and chain them in ADK. 

First build local mcp server by following:

```
cd weather_mcp_server
npm i
npm run build
```

Next to call it from ADK:

```
cd weather_adk_python
pip install google-adk
```

Add .env file and add `GEMINI_API_KEY` and `GOOGLE_MAPS_API_KEY`.
Update the `agent.py` with correct Topic ARN, region and profile.

Run `adk web`.

For more information or to follow from scratch checkout the above article!
