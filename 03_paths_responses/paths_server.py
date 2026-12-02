"""
Section 03: Multiple Paths & Creative Responses

TODO: Build a webhook server with multiple creative endpoints!
This module focuses on different paths, response types, and adding personality.

Hint: Start with simple endpoints, then make them more creative!
"""

# TODO: Import FastAPI and response types
# Hint: from fastapi import FastAPI, Response
# Hint: from fastapi.responses import HTMLResponse
# TODO: Import any other modules you need (random, datetime, etc.)

from fastapi import FastAPI, Response
from fastapi.responses import HTMLResponse
import random
import datetime


# TODO: Create your FastAPI application instance
# Hint: Add a title and description to make it professional

app = FastAPI(title="Multi-Path Webhook Server", description="A webhook server with multiple creative endpoints")

# TODO: Create a root endpoint that returns server information
# Hint: @app.get("/")
@app.get("/")
def root():
    """
    TODO: Return basic information about your webhook server
    
    Include:
    - Server name/title
    - Available endpoints  
    - Instructions for getting started
    
    Make it welcoming and informative!
    """
    return {
        "server": "Multi-Path Webhook Server",
        "message": "Greetings. Welcome to the Multi-Path Webhook Server. I hope you enjoy exploring the various endpoints. I also want to let you know that this is highly experimental and for learning purposes.",
        "endpoints": "The available endpoints are: /, /ascii, /status, /echo, /joke, /time, and /device/{device_type}"
    }


# TODO: Create an ASCII art endpoint
# Hint: @app.get("/ascii") 
@app.get("/ascii")
def ascii_art():
    """
    TODO: Return fun ASCII art related to networking or webhooks
    
    Use Response(content, media_type="text/plain") for proper text display
    
    Ideas for ASCII art:
    - Network diagram
    - Webhook flow
    - Server status
    - Router/switch representation
    """
    
    # TODO: Create your ASCII art (use triple quotes for multi-line)
    art = """
    🌐  Network diagram
    ┌─────────┐
    │ Internet│
    └────┬────┘ 
         │
    ┌────┴────┐
    │ Router  │
    └────┬────┘ 
         │
    ┌────┴────┐       ┌─────┐
    │ Switch  │_______| AP  | ) ) ) ) ) )  Device
    └────┬────┘       └─────┘
         │
    ┌────┴────┐
    │ Server  │
    └─────────┘

    """
    
    # TODO: Return as plain text response
    # Hint: return Response(art, media_type="text/plain")
    return Response(art, media_type="text/plain")


# TODO: Create a status endpoint with query parameter support
# Hint: @app.get("/status")
@app.get("/status")
def get_status(format: str = "json"):
    """
    TODO: Return server status in different formats
    
    Support query parameters:
    - /status (default JSON)
    - /status?format=json (JSON format)
    - /status?format=ascii (ASCII art format)
    - /status?format=html (HTML format)
    """
    
    if format == "ascii":
        # TODO: Return ASCII status art
        ascii_status = """

        ✅ SERVER STATUS ✅
        ==================
        🔋 Power: Good
        📡 Network: Connected
        💾 Memory: Available
        """
        # TODO: Return as plain text
        return Response(ascii_status, media_type="text/plain")
        
    elif format == "html":
        # TODO: Return HTML status page
        html_content = """
        <h1>🚀 Webhook Server Status</h1>
        <p>TODO: Add HTML status information</p>
        <ul>
            <li>Status: Healthy</li>
            <li>Uptime: Running</li>
            <li>Endpoints: Active</li>
        </ul>
        """
        # TODO: Return as HTML response
        return HTMLResponse(html_content, media_type="text/html")
        
    else:
        # TODO: Return JSON status (default)
        return {
            "status": "Healthy",
            "server": "webhook-server",
            "endpoints_active": "We Currently have 7 active endpoints"
        }


# TODO: Create an echo endpoint that reflects back what you send
# Hint: @app.post("/echo")
@app.post("/echo")
def echo_webhook(data: dict):
    """
    TODO: Create an echo webhook that returns what you send it
    
    This is useful for testing webhook payloads.
    Return the received data along with some metadata.
    """
    # TODO: Import datetime if you want timestamps
    # from datetime import datetime
    
    return {
        "echo": data,
        "received_at": datetime.datetime.now(),
        "message": "Echo webhook received your data!"
    }


# TODO: Create a random response endpoint  
# Hint: @app.get("/random")
@app.get("/random")
def random_response():
    """
    TODO: Return a different response each time it's called
    
    Ideas:
    - Random network facts
    - Random motivational messages
    - Random ASCII art
    - Random status messages
    """
    
    # TODO: Import random module if needed
    # import random
    
    # TODO: Create lists of random content
    responses = [
        "If it is any other version, smoke'em if you got 'em.",
        "A Bible text without context is pretext.", 
        "Trying to use the NIV is like trying to shave with a banana."
    ]
    
    # TODO: Return a random choice
    return {"message": random.choice(responses)}


# TODO: Create a path parameter endpoint
# Hint: @app.get("/device/{device_type}")
@app.get("/device/{device_type}")
def device_info(device_type: str):
    """
    TODO: Return information based on the device type in the URL
    
    Examples:
    - /device/router
    - /device/switch
    - /device/firewall
    
    Return different information for each device type.
    """
    
    # TODO: Create device information based on device_type
    device_data = {
        "Access Point": "Ubiquiti UniFi AP",
        "router": "Extreme 5420",
        "switch": "Cisco Catalyst 9300", 
        "firewall": "Palo Alto PA-220"
    }
    
    # TODO: Return appropriate device information
    return {
        "device_type": device_type,
        "info": device_data.get(device_type, "Unknown device type")
    }


# TODO (Optional): Add any creative endpoints you want!
# Ideas:
# - Network joke endpoint
# - Current time in different formats
# - Simple calculator for network subnets
# - Server statistics
# - Fun facts about networking

# TODO: @app.get("/joke") - Network jokes
# TODO: @app.get("/time") - Current time with ASCII art
# TODO: @app.get("/calc/{subnet}") - Simple subnet info

@app.get("/joke")
def network_joke():
    jokes = [
        "Why did the router break up with the switch? It found a better connection.",
        "Why did the network admin go broke? Too many bad packets.",
        "Why did the computer get cold? It left its Windows open."
    ]
    return {"joke": random.choice(jokes)}

@app.get("/time")
def current_time():
    return {"current_time": f"{datetime.datetime.now()}"}


if __name__ == "__main__":
    print("🛤️  Multiple Paths & Creative Responses Server")
    print("=" * 50)
    print("To run this server:")
    print("1. Complete all TODO items above")
    print("2. Run: uvicorn paths_server:app --reload --host 0.0.0.0 --port 8000")
    print("3. Visit: http://localhost:8000/docs")
    print()
    print("Planned endpoints:")
    print("  GET  /              - Server information")
    print("  GET  /ascii         - ASCII art display")
    print("  GET  /status        - Status (supports ?format=ascii/html/json)")
    print("  POST /echo          - Echo webhook")
    print("  GET  /random        - Random responses")
    print("  GET  /device/{type} - Device information")
    print()
    print("💡 Try different formats: /status?format=ascii")
    print("🎨 Make it creative and fun!")
