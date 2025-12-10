from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client
import asyncio


async def main():
    #Valid expected token use this to test if the simple token verifier is working
    # EXPECTED_TOKEN = "super-secret-token"

    #Invalid expected token use this to test if the simple token verifier is working
    EXPECTED_TOKEN = "invalid-token"


    # Add the authorization headers
    headers = {
        "Authorization": f"Bearer {EXPECTED_TOKEN}",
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