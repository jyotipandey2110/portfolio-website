#!/usr/bin/env python3
"""
Figma MCP Client - Connect and interact with Figma MCP Server
"""

import json
import subprocess
import time

class FigmaMCPClient:
    def __init__(self, server_url="http://127.0.0.1:3845/mcp"):
        self.server_url = server_url
        self.request_id = 1
        
    def send_request(self, method, params=None):
        """Send a JSON-RPC request to the MCP server using curl"""
        payload = {
            "jsonrpc": "2.0",
            "method": method,
            "params": params or {},
            "id": self.request_id
        }
        self.request_id += 1
        
        # Use curl with SSE support
        cmd = [
            "curl", "-s", "-N", "-X", "POST", self.server_url,
            "-H", "Content-Type: application/json",
            "-H", "Accept: application/json, text/event-stream",
            "-d", json.dumps(payload)
        ]
        
        result = subprocess.run(cmd, capture_output=True, text=True)
        output = result.stdout
        
        # Parse SSE response
        for line in output.split('\n'):
            if line.startswith('data:'):
                data = line[5:].strip()
                if data:
                    try:
                        parsed = json.loads(data)
                        if "result" in parsed:
                            return parsed["result"]
                        if "error" in parsed:
                            print(f"Error: {parsed['error']}")
                            return None
                    except json.JSONDecodeError:
                        continue
        return None
    
    def send_notification(self, method, params=None):
        """Send a notification (no response expected)"""
        payload = {
            "jsonrpc": "2.0",
            "method": method,
            "params": params or {}
        }
        
        cmd = [
            "curl", "-s", "-N", "-X", "POST", self.server_url,
            "-H", "Content-Type: application/json",
            "-H", "Accept: application/json, text/event-stream",
            "-d", json.dumps(payload)
        ]
        
        subprocess.run(cmd, capture_output=True, text=True)
    
    def initialize(self):
        """Initialize the MCP connection"""
        params = {
            "protocolVersion": "2024-11-05",
            "capabilities": {
                "tools": {},
                "resources": {},
                "prompts": {}
            },
            "clientInfo": {
                "name": "kilo-code-mcp-client",
                "version": "1.0.0"
            }
        }
        result = self.send_request("initialize", params)
        if result:
            server_info = result.get("serverInfo", {})
            print(f"✓ Connected to {server_info.get('name', 'Unknown')} v{server_info.get('version', 'Unknown')}")
            
            # Send initialized notification to complete handshake
            self.send_notification("notifications/initialized", {})
            time.sleep(0.5)  # Give server time to load tools
            
            return result
        return None
    
    def list_tools(self):
        """List available tools"""
        result = self.send_request("tools/list", {})
        if result and "tools" in result:
            return result["tools"]
        return []
    
    def call_tool(self, tool_name, arguments):
        """Call a specific tool"""
        params = {
            "name": tool_name,
            "arguments": arguments
        }
        return self.send_request("tools/call", params)
    
    def list_resources(self):
        """List available resources"""
        result = self.send_request("resources/list", {})
        return result.get("resources", []) if result else []
    
    def list_prompts(self):
        """List available prompts"""
        result = self.send_request("prompts/list", {})
        return result.get("prompts", []) if result else []

def main():
    client = FigmaMCPClient()
    
    print("=" * 60)
    print("       Figma MCP Client - Connected to Kilo Code")
    print("=" * 60)
    
    # Initialize connection
    print("\n[1] Initializing connection to Figma MCP Server...")
    result = client.initialize()
    if not result:
        print("✗ Failed to initialize connection")
        return
    
    # List tools
    print("\n[2] Fetching available tools...")
    tools = client.list_tools()
    print(f"    Found {len(tools)} tools:")
    for i, tool in enumerate(tools, 1):
        print(f"    {i}. {tool.get('name', 'Unknown')}")
        if 'description' in tool:
            desc = tool['description'][:70]
            print(f"       → {desc}...")
    
    # List resources
    print("\n[3] Fetching available resources...")
    resources = client.list_resources()
    print(f"    Found {len(resources)} resources")
    
    # List prompts
    print("\n[4] Fetching available prompts...")
    prompts = client.list_prompts()
    print(f"    Found {len(prompts)} prompts")
    
    print("\n" + "=" * 60)
    print("✓ SUCCESS: Figma MCP Server is connected and ready!")
    print("=" * 60)
    print(f"\nServer URL: {client.server_url}")
    print(f"Protocol: MCP 2024-11-05")
    print("\nYou can now use Figma MCP tools with Kilo Code.")
    
    # Check for Figma API token
    import os
    figma_token = os.environ.get('FIGMA_API_TOKEN', os.environ.get('FIGMA_TOKEN', ''))
    if not figma_token:
        print("\n⚠ Note: For full functionality, set FIGMA_API_TOKEN environment variable")
        print("  Example: export FIGMA_API_TOKEN=your_figma_token_here")

if __name__ == "__main__":
    main()
