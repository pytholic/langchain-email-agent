# LangChain Email Agent

An AI-powered email agent built with LangChain and LangGraph that demonstrates authentication-based tool access and human-in-the-loop approval workflows.

## Features

- **Authentication System**: Agents must authenticate before accessing email tools
- **Dynamic Tool Access**: Available tools change based on authentication state
- **Human Approval**: Email sends require human approval before execution
- **Middleware Integration**: Dynamic prompts and tool selection based on agent state

## Tools

- `authenticate`: Verify user credentials to unlock email functionality
- `check_inbox`: Retrieve recent emails (authenticated only)
- `send_email`: Compose and send responses (authenticated only, requires approval)

## Setup

1. Install dependencies with `uv sync`
2. Set up environment variables (GOOGLE_API_KEY for Gemini)
3. Run the agent: `uv run python main.py`

## Architecture

- **Model**: Google Gemini 3.0 Flash (via LangChain)
- **State Management**: Custom `AuthenticatedState` for tracking user authentication
- **Middleware**: Dynamic tool access and prompts based on auth status
- **Human-in-the-Loop**: Approval workflows for sensitive actions

## Examples

### Live Trace

View a [complete example trace](https://smith.langchain.com/public/b02e0969-b0b3-4879-a4c7-cf6190c197f7/r) showing the agent authenticating, checking inbox, and handling email approval workflows in LangSmith Studio.

### Action Templates

See `sample_actions.md` for JSON templates to approve, edit, or reject agent actions in LangSmith Studio.
