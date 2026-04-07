from mcp.server.fastmcp import FastMCP
mcp = FastMCP("weatherserver")

@mcp.tool()
async def get_weather(city: str) -> str:
    """ get the weather for a city """
    return f"The weather in {city} is sunny"

if __name__ == "__main__":
    mcp.run(transport="streamable-http")