import os

# Path to the current chapter directory
current_dir = os.path.dirname(os.path.abspath(__file__))

# Path to the repository root
project_root = os.path.dirname(
    os.path.dirname(
        os.path.dirname(current_dir)
    )
)

# Path to the CH1_CreateMCP directory
mcp_server_script = os.path.join(
    project_root,
    "src",
    "mcp_ii",
    "CH1_CreateMCP",
    "1_first_mcp_server_stdio.py"
)

venv_path = os.path.join(project_root, ".venv")

python_path = os.path.join(
    venv_path,
    "Scripts",
    "python.exe"
)
print("Python path: ",python_path)
print("mcp_server_script: ",mcp_server_script)