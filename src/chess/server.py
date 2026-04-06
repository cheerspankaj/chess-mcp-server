from mcp.server.fastmcp import FastMCP

mcp = FastMCP("chessserver")

from chess.chess_api import get_player_profile, get_player_stats

@mcp.tool()
def get_chess_player_profile(username: str):
    """Get the public profile for a chess.com player by user name """
    return get_player_profile(username)

@mcp.tool()
def get_chess_player_stats(username: str):
    """Get the statistics for a chess.com player by user name."""
    return get_player_stats(username)

def main():
    mcp.run(transport="stdio")

if __name__ == "__main__":    
    main()
