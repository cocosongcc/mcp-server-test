
from fastmcp import FastMCP

app = FastMCP("My MCP Server")

# 提供一個加法工具
@app.tool
def add(a: int, b: int) -> int:
    """返回兩個整數的和"""
    return a + b
