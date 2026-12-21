# Opens the portable Blender with the MCP server already started (no clicking needed).
# Run: powershell -File tools/start_blender_mcp.ps1
$blender = "C:\Users\Atomi\Tools\blender-5.3.1-windows-x64\blender.exe"
$script = Join-Path $PSScriptRoot "start_mcp_server.py"
Start-Process $blender -ArgumentList "--python", "`"$script`""
