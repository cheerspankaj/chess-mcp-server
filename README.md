Install this MCP server by adding the following JSON code to your JSON config file

''' JSON

 "chessserver": {
      "command": "uvx",
      "args": [
        "--from",
        "git+https://github.com/cheerspankaj/chess-mcp-server.git",
        "chess"
      ]
    }

'''