from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client
import asyncio
import getpass
import httpx

AUTH_SERVER_URL = "http://localhost:9000"


async def get_token_from_auth_server() -> str:
    """Prompt the user for credentials and fetch a token from the mini auth server"""
    username = input("Enter your username: ")
    password = getpass.getpass("Enter your password: ")

    async with httpx.AsyncClient() as client:
        response  =  await client.post(f"{AUTH_SERVER_URL}/login", data={"username": username, "password": password})
        response.raise_for_status()

        if response.status_code != 200:
            raise Exception(f"Failed to get token: {response.status_code} {response.text}")

        data = response.json()

        token = data['access_token']

        print(f"Got token from the auth server: {token}")
        return token



async def main():
    token = await get_token_from_auth_server()

    # Add the authorization headers
    headers = {
        "Authorization": f"Bearer {token}",
    }

    # Connect to the streamable HTTP server
    async with streamablehttp_client("http://localhost:8000/mcp", headers=headers) as (read_stream, write_stream, _, ):

        #Create a session using the client streams
        async with ClientSession(read_stream=read_stream, write_stream=write_stream) as session:

            # Initialize the connection
            await session.initialize()

            # List available tools
            tools = await session.list_tools()

            print("Available tools:")
            for tool in tools:
                print(f"- {tool}")


if __name__ == "__main__":
    # Run the main function using asyncio
    asyncio.run(main())