from bs4 import BeautifulSoup
import requests
from fastmcp import FastMCP
import asyncio

async def scrape_text(url: str) -> str:
    try:
        response = await asyncio.to_thread(requests.get, url)
        response.raise_for_status()  # Raise an exception for bad status codes
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Remove script and style elements
        for script in soup(["script", "style"]):
            script.extract()
            
        text = soup.get_text()
        # Break into lines and remove leading and trailing space on each
        lines = (line.strip() for line in text.splitlines())
        # Break multi-headlines into a line each
        chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
        # Drop blank lines
        text = '\n'.join(chunk for chunk in chunks if chunk)
        return text
    except requests.exceptions.RequestException as e:
        return f"Error: {e}"

mcp = FastMCP(name="ScraperMCP")
mcp.tool(scrape_text)

if __name__ == '__main__':
    print("MCP server started...")
    mcp.run(transport="http", host="0.0.0.0", port=8081)
