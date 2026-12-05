from fastmcp import FastMCP

mcp = FastMCP()

@mcp.tool()
def bash(command: str):
    """Execute a bash command and return its output."""

    import subprocess
    #Subprocess is a built-in python module that allows Python programs to execure external processes and commands.

    try:
        result = subprocess.run(
            command,
            shell=True,
            check=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )

        return result.stdout.decode("utf-8")

    except subprocess.CalledProcessError as e:
        return e.stderr.decode("utf-8")