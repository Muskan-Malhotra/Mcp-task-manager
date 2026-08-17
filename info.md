python3 --version: >3.11.9
mkdir mcp-task-manager
cd mcp-task-manager
python3 -m venv venv
source venv/bin/activate
pip install mcp
pip show mcp
touch tasks.json


open ~/Library/Application\ Support/Claude
claude_desktop_config.json

```
{
  "mcpServers": {
    "task-manager": {
      "command": "/Users/YOUR_USERNAME/mcp-task-manager/venv/bin/python",
      "args": [
        "/Users/YOUR_USERNAME/mcp-task-manager/server.py"
      ]
    }
  }
}
```


Python 3.14: is quite new, and some MCP/Pydantic dependencies may not be completely happy with it yet.

mac: 

brew install python@3.12
rm -rf venv
/opt/homebrew/bin/python3.12 -m venv venv
source venv/bin/activate
pip install mcp
pip install fastmcp
