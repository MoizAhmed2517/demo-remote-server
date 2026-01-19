import random
from fastmcp import FastMCP
import json

mcp = FastMCP(name="Demo-Server-Remote")

@mcp.tool
def random_number(min_value: int = 1, max_value: int = 10):
    """Generate a random number between min_value and max_value"""
    return random.randint(min_value, max_value)

@mcp.tool
def add_numbers(a: float, b:float) -> float:
    """Adds two numbers and return the result"""
    return a+b


@mcp.resource("info://server")
def server_info():
    """Return server information"""
    info = {
        "name": "Demo-Server-Remote",
        "version": "1.0.0",
        "description": "A demo server for testing",
        "tools": ["add_numbers", "random_number"]
    }
    return json.dumps(info, indent=2)


if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0", port=8000)