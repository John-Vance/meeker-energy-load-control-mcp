#!/usr/bin/env python3
"""
Meeker Energy Load Control MCP Server

An MCP (Model Context Protocol) server that provides real-time load control
status information from Meeker Cooperative (https://www.meeker.coop).
"""

from fastmcp import FastMCP
import httpx
from bs4 import BeautifulSoup

mcp = FastMCP("meeker-energy-load-control")


@mcp.tool()
async def get_load_control_status() -> dict:
    """Get the current load control status from Meeker Cooperative.
    
    Returns information about scheduled load control programs including:
    - Electric Vehicle (EV) Charging
    - Peak Shave Water Heating  
    - Dual Fuel Heating
    - Generators
    
    Each program includes probability (Scheduled, Likely, Possible) and expected time windows.
    """
    url = "https://www.meeker.coop/load-control-status/"
    
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.5"
    }
    
    async with httpx.AsyncClient(headers=headers, follow_redirects=True) as client:
        response = await client.get(url, timeout=30.0)
        response.raise_for_status()
    
    soup = BeautifulSoup(response.text, "html.parser")
    
    table = soup.find("table")
    if not table:
        return {"error": "Could not find load control table on page"}
    
    programs = []
    last_updated = None
    
    rows = table.find_all("tr")
    for row in rows:
        cells = row.find_all(["td", "th"])
        if len(cells) >= 3:
            program = cells[0].get_text(strip=True)
            probability = cells[1].get_text(strip=True)
            expected_time = cells[2].get_text(strip=True)
            
            # Skip header row
            if program == "PROGRAM":
                continue
            
            # Extract last updated timestamp
            if "Last Updated" in program:
                last_updated = program.replace("Last Updated:", "").strip()
                continue
            
            # Skip empty rows
            if not program:
                continue
            
            programs.append({
                "program": program,
                "probability": probability,
                "expected_time": expected_time if expected_time else None
            })
    
    return {
        "programs": programs,
        "last_updated": last_updated,
        "source_url": url
    }


if __name__ == "__main__":
    mcp.run(transport="sse", host="0.0.0.0", port=8088)
