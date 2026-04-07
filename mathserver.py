from mcp.server.fastmcp import FastMCP

mcp = FastMCP("mathserver")

@mcp.tool()
def add(a: int, b: int) -> int:
    """ adds two numbers together """
    return a + b

@mcp.tool()
def multiple(a: int, b: int) -> int:
    """ multiplies two numbers together """
    return a * b

if __name__ == "__main__":
    mcp.run(transport="stdio")