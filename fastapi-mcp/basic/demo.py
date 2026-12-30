from fastapi import FastAPI

app = FastAPI(title="Shop")
mcp = app.mcp()


stock = {"mug": 5, "lamp": 2}

@mcp.tool()
@app.get("/items/{item}/stock")
def get_stock(item: str) -> int:
    """Get the number of units of an item in stock."""
    return stock.get(item, 0)
