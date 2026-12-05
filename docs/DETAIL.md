# SketchUp bridge

Connects DeepSeek Harness to a running SketchUp 2026 session over the
[sketchup-mcp2](https://github.com/zinin/sketchup-mcp2) MCP server.

## What it does

The bundle inserts one MCP client row (`sketchup`) that starts the
`sketchup-mcp2` stdio server with the bundled Python runtime. The server talks
to the SketchUp extension over `127.0.0.1:9876` and exposes its tools as
`mcp__sketchup__*`.

Tools cover geometry creation, materials, booleans, chamfers and fillets,
mortise-and-tenon joinery, export (skp/obj/dae/stl/png/jpg), model
introspection, layers, selection, screenshots, undo, and `eval_ruby` for
anything else.

LayOut has no Ruby console of its own, but its Ruby API ships inside SketchUp.
LayOut documents are therefore opened, edited in Ruby, saved and exported
through `eval_ruby`, for example `Layout::Document.open(path)`.

## Requirements

- SketchUp 2026 with the sketchup-mcp2 extension installed and its server
  started (**Extensions → MCP Server → Start Server**).
- Python packages for the server installed at `%LOCALAPPDATA%\SuMCP\pylibs`.
- The token is read at startup from `%APPDATA%\MCPforSketchUp\auth_token`; it
  is never stored in this package.

## Limitations

- SketchUp must be running with the server started; nothing works headless.
- Lengths are millimetres, angles degrees.
- Editing a component instance placed more than once is refused by the server.
- LayOut is manipulated through its Ruby API from SketchUp, not by driving the
  LayOut window.
