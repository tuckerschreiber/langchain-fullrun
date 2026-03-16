# langchain-fullrun

LangChain integration for [Fullrun](https://www.fullrun.app) — manage Google Ads from AI agents.

## Installation

```bash
pip install langchain-fullrun
```

## Quick start

```python
from langchain_fullrun import FullrunToolkit

# Initialize with your API key
toolkit = FullrunToolkit(api_key="frun_your_key_here")

# Get all tools
tools = toolkit.get_tools()

# Use with any LangChain agent
from langchain.agents import create_tool_calling_agent
from langchain_anthropic import ChatAnthropic

llm = ChatAnthropic(model="claude-sonnet-4-20250514")
agent = create_tool_calling_agent(llm, tools, prompt)
```

## Tools

| Tool | Description |
|------|-------------|
| `fullrun_triage` | Diagnose Google Ads account health. Returns prioritized issues. |
| `fullrun_list_campaigns` | List all campaigns with status, budget, and metrics. |
| `fullrun_get_performance` | Get account performance metrics for 1-90 days. |
| `fullrun_list_keywords` | List keywords with performance data. |
| `fullrun_run_optimization` | Trigger AI-powered optimization. Rate limited to 1/hour. |

## Configuration

```python
# Via constructor
toolkit = FullrunToolkit(api_key="frun_...")

# Via environment variable
import os
os.environ["FULLRUN_API_KEY"] = "frun_..."
toolkit = FullrunToolkit()
```

## Example: Autonomous Google Ads agent

```python
from langchain_fullrun import FullrunToolkit
from langchain_anthropic import ChatAnthropic
from langgraph.prebuilt import create_react_agent

toolkit = FullrunToolkit()
tools = toolkit.get_tools()

llm = ChatAnthropic(model="claude-sonnet-4-20250514")
agent = create_react_agent(llm, tools)

# The agent will triage, investigate, and optimize
result = agent.invoke({
    "messages": [{"role": "user", "content": "Check my Google Ads account health and fix any critical issues."}]
})
```

## Links

- [Fullrun](https://www.fullrun.app) — AI-powered Google Ads management
- [MCP Server](https://www.npmjs.com/package/@fullrun/mcp) — for Claude Desktop and Cursor
- [CLI](https://www.npmjs.com/package/fullrun) — for any agent that can run shell commands

## License

MIT
