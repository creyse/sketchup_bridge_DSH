"""Launch the sketchup-mcp2 stdio server with its dependencies and token.

Dependencies live outside the workspace (C:\\Users\\Nikita M\\AppData\\Local\\SuMCP\\pylibs)
because pip cannot install into the workspace under the DSH file sandbox.
The MCP token is read from the file the SketchUp extension writes, so it never
appears in a config file or in conversation text.
"""

import os
import sys

LIBS = os.path.join(os.environ.get("LOCALAPPDATA", ""), "SuMCP", "pylibs")
TOKEN_FILE = os.path.join(
    os.environ.get("APPDATA", ""), "MCPforSketchUp", "auth_token"
)

# A --target install skips the pywin32 post-install step, so its directories are
# added by hand: the .py shims live in win32/lib, the DLLs in pywin32_system32.
for extra in ("win32", os.path.join("win32", "lib"), "pythonwin", "pywin32_system32", ""):
    path = os.path.join(LIBS, extra) if extra else LIBS
    if os.path.isdir(path) and path not in sys.path:
        sys.path.append(path)
os.environ["PATH"] = os.path.join(LIBS, "pywin32_system32") + os.pathsep + os.environ.get("PATH", "")

if os.path.exists(TOKEN_FILE):
    with open(TOKEN_FILE, "r", encoding="utf-8") as handle:
        token = handle.read().strip()
    if token:
        os.environ["SKETCHUP_MCP_TOKEN"] = token

os.environ.setdefault("SKETCHUP_MCP_LOG_LEVEL", "INFO")

from sketchup_mcp.server import main  # noqa: E402  (after sys.path setup)

if __name__ == "__main__":
    main()
