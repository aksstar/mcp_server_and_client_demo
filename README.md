# MCP Server and ADK Agent

This project contains a simple MCP (Model Context Protocol) server and an ADK (Agent Development Kit) agent that connects to it.

## Project Structure

- `server.py`: The MCP server that exposes a `scrape_text` tool.
- `Dockerfile`: The Dockerfile to build and run the MCP server.
- `requirements.txt`: The Python dependencies for the project.
- `adk_agent/`: The directory containing the ADK agent.
  - `agent.py`: The ADK agent that connects to the MCP server.
  - `.env`: The configuration file for the agent.

## Setup and Run

### 1. Build and Run the MCP Server

First, build and run the MCP server in a Docker container.

```bash
# Build the Docker image
docker build -t mcp-server .

# Run the Docker container
# This will run the server on port 8088
docker run -d -p 8088:8080 --name mcp-server-instance mcp-server
```

### 2. Run the ADK Agent

Once the MCP server is running, you can run the ADK agent.

```bash
# Make sure you have the GOOGLE_API_KEY environment variable set.
# You can also put it in the adk_agent/.env file.
export GOOGLE_API_KEY=<your_api_key>

# Run the agent
adk run adk_agent/
```

The agent will connect to the MCP server and you can interact with it in the terminal.
