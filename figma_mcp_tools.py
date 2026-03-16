#!/usr/bin/env python3
"""
Figma MCP Client - Connect and interact with Figma MCP Server
"""

import json
import subprocess

class FigmaMCPClient:
    def __init__(self, server_url="http://127.0.0.1:3845/mcp"):
        self.server_url = server_url
        self.request_id = 1
        
    def send_raw_request(self, payload):
        """Send a raw JSON-RPC request using curl"""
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
                        return parsed
                    except json.JSONDecodeError:
                        continue
        return None
    
    def initialize_and_list_tools(self):
        """Initialize connection and list tools"""
        # Initialize
        init_payload = {
            "jsonrpc": "2.0",
            "method": "initialize",
            "params": {
                "protocolVersion": "2024-11-05",
                "capabilities": {"tools": {}, "resources": {}, "prompts": {}},
                "clientInfo": {"name": "kilo-code", "version": "1.0"}
            },
            "id": 1
        }
        
        result = self.send_raw_request(init_payload)
        if not result or "result" not in result:
            print("Failed to initialize")
            return None
        
        print(f"✓ Connected to {result['result']['serverInfo']['name']} v{result['result']['serverInfo']['version']}")
        
        # Send initialized notification
        notif_payload = {"jsonrpc": "2.0", "method": "notifications/initialized", "params": {}}
        self.send_raw_request(notif_payload)
        
        # List tools
        tools_payload = {"jsonrpc": "2.0", "method": "tools/list", "params": {}, "id": 2}
        tools_result = self.send_raw_request(tools_payload)
        
        if tools_result and "result" in tools_result:
            return tools_result["result"].get("tools", [])
        return []
    
    def call_tool(self, tool_name, arguments):
        """Call a specific tool"""
        payload = {
            "jsonrpc": "2.0",
            "method": "tools/call",
            "params": {"name": tool_name, "arguments": arguments},
            "id": self.request_id
        }
        self.request_id += 1
        return self.send_raw_request(payload)

def main():
    client = FigmaMCPClient()
    
    print("=" * 60)
    print("  Figma MCP Client - Listing Available Tools")
    print("=" * 60)
    
    tools = client.initialize_and_list_tools()
    
    print(f"\n📋 Found {len(tools)} tools:")
    for i, tool in enumerate(tools, 1):
        print(f"\n{i}. {tool.get('name', 'Unknown')}")
        if 'description' in tool:
            print(f"   {tool['description']}")
        if 'inputSchema' in tool:
            print(f"   Input: {json.dumps(tool['inputSchema'], indent=6)}")
    
    if not tools:
        print("\n⚠ No tools available. Make sure Figma Dev Mode is enabled.")
        print("   Go to Figma → Settings → Dev Mode → Enable")

if __name__ == "__main__":
    main()
