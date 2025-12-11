from mcp.server.auth.settings import AuthSettings
from mcp.server.fastmcp import FastMCP
from pydantic import AnyHttpUrl
from simple_token_verifier import SimpleTokenVerifier


# Create MCP server with auth
mcp = FastMCP(
    "Authenticated MCP Server",
    #Attach our token verifier
    token_verifier=SimpleTokenVerifier("http://localhost:9000/introspect"),

    # Add auth metadata so client knows this server is protected
    auth=AuthSettings(
        issuer_url="http://localhost:9000",
        required_scopes=["read", "write", "admin"],
        resource_server_url=AnyHttpUrl("http://localhost:8000/mcp"),
    )
)


# Add tools that need authentication to be accessed
@mcp.tool()
def get_user_info(user_id: str) -> dict:
    """Get user information by user ID"""
    return {
        "user_id": user_id,
        "name": "John Doe",
        "email": "john.doe@example.com",
    }


if __name__ == "__main__":
    mcp.run(transport="streamable-http")
