# Run by Blender at start-up (tools/start_blender_mcp.ps1): starts the MCP server without clicks.
import bpy


def _go():
    try:
        bpy.ops.blendermcp.start_server()
        print("MCP started")
    except Exception as e:
        print("MCP start failed", e)
    return None


bpy.app.timers.register(_go, first_interval=3.0)
