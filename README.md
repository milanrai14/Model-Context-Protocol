# Model Context Protocol (MCP)

**Building, integrating, testing, and deploying MCP servers and clients with Python.**

A hands-on engineering project exploring the **Model Context Protocol (MCP)** and its role in connecting AI applications with external tools and services.

This repository covers the development of custom MCP servers and clients, STDIO and Streamable HTTP transports, third-party MCP integrations, Python package development, gateway orchestration, and Docker-based deployment.

The project follows a modular, chapter-based structure, with practical implementations using Python, FastMCP, LangChain, LangGraph, MCP Inspector, and Docker.

## Core Areas

| **Area** | **Implementation** |
|---|---|
| MCP Server Development | Building custom MCP servers using FastMCP |
| MCP Client Development | Connecting to servers using the MCP Python SDK |
| Transport Protocols | STDIO and Streamable HTTP |
| MCP Inspector | Inspecting, testing, and debugging MCP servers and tools |
| LangChain Integration | Discovering and invoking MCP tools through LangChain |
| Third-Party Integrations | Connecting community MCP servers and Tavily |
| Python Packaging | Structuring and testing distributable Python packages |
| MCP Gateway | Exploring centralized tool orchestration |
| Containerization | Docker-based MCP application deployment |

## Technology Stack

**Languages:** Python, JavaScript

**MCP & AI:** MCP Python SDK, FastMCP, LangChain, LangGraph

**MCP Development Tools:** MCP Inspector

**Package Management:** uv, pip, npm, PyPI

**External Integrations:** Tavily, Community MCP Servers

**Deployment:** Docker

## Project Architecture

```text
Model-Context-Protocol/
│
├── src/
│   └── mcp_ii/
│       │
│       ├── CH-1_CreateMCP/
│       │   ├── __init__.py
│       │   ├── 1_first_mcpserver_stdio.py
│       │   ├── 2_python_client.py
│       │   └── 3_langchain_client.py
│       │
│       ├── CH-2_HTTP_MCP/
│       │   ├── 1_http_mcp_server.py
│       │   ├── 2_langchain_client.py
│       │   └── tests.py
│       │
│       ├── CH-3_ThirdParty_MCPs/
│       │   ├── community_mcp.py
│       │   └── tavily_mcp.py
│       │
│       ├── CH-4_PyPI_MCP/
│       │   ├── 1_test_package.py
│       │   └── 2_client.py
│       │
│       ├── CH-5_MCP_Gateway/
│       │   └── gateway.py
│       │
│       ├── CH-6_MCP_Docker/
│       │   ├── Dockerfile
│       │   ├── requirements.txt
│       │   └── app/
│       │       └── gateway.py
│       │
│       ├── MCP_PYPI/
│       │   ├── pyproject.toml
│       │   ├── README.md
│       │   └── src/
│       │       └── agentic_terminal/
│       │           ├── __init__.py
│       │           ├── main.py
│       │           └── tools.py
│       │
│       
│           
│
├── pyproject.toml
├── uv.lock
├── .gitignore
├── package.json
├── .python-version
└── README.md
```

## Learning Modules

### CH-1: Create MCP – STDIO Transport

- Building an MCP server using FastMCP.
- Understanding STDIO-based communication.
- Creating MCP clients using the official Python SDK.
- Connecting MCP tools with LangChain.

### CH-2: HTTP MCP – Streamable HTTP

- Building MCP servers using HTTP transport.
- Understanding Streamable HTTP communication.
- Connecting HTTP-based MCP servers with clients.
- Testing server functionality and communication.

### CH-3: Third-Party MCP Integrations

- Connecting to community-developed MCP servers.
- Discovering and executing external MCP tools.
- Integrating Tavily for web search capabilities.
- Understanding third-party MCP integration patterns.

### CH-4: PyPI MCP – Python Packaging

- Organizing reusable Python packages.
- Creating package configurations with `pyproject.toml`.
- Testing custom package functionality.
- Connecting clients to packaged MCP tools.

### CH-5: MCP Gateway – Orchestration

- Exploring centralized MCP gateway architecture.
- Managing multiple MCP tools and integrations.
- Understanding tool orchestration patterns.

### CH-6: MCP with Docker – Deployment

- Containerizing MCP applications.
- Managing application dependencies.
- Organizing Docker-based deployment environments.
- Exploring production-oriented deployment patterns.

## MCP Inspector

[MCP Inspector](https://github.com/modelcontextprotocol/inspector) is an interactive development tool for inspecting, testing, and debugging MCP servers.

It helps developers:

- Connect to MCP servers using supported transports.
- Discover available tools and their input schemas.
- Execute tools and inspect their responses.
- Explore server capabilities and resources.
- Debug MCP communication during development.

### Launch MCP Inspector

```bash
npx @modelcontextprotocol/inspector
```

Open the local Inspector interface and configure the appropriate server command and transport to test your MCP implementation.

## Getting Started

### Prerequisites

- Python 3.11+
- [uv](https://docs.astral.sh/uv/)
- [Node.js and npm](https://nodejs.org/)
- [MCP Inspector](https://github.com/modelcontextprotocol/inspector)
- [Docker](https://www.docker.com/) (for containerization examples)

### Installation

**1. Clone the repository**

```bash
git clone https://github.com/milanrai14/Model-Context-Protocol.git
cd Model-Context-Protocol
```

**2. Create a virtual environment**

```bash
uv venv
```

**3. Activate the environment**

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

**4. Install project dependencies**

```bash
uv sync
```

**5. Run an MCP server**

For example, run the first STDIO MCP server:

```bash
python src/mcp_ii/CH-1_CreateMCP/1_first_mcpserver_stdio.py
```

Run the corresponding client separately to establish communication with the server.

**6. Launch MCP Inspector**

```bash
npx @modelcontextprotocol/inspector
```

Use the Inspector interface to connect to and test your MCP server.

## Key Engineering Concepts

This project explores practical implementations of:

- MCP architecture, lifecycle, and capability negotiation.
- MCP server and client communication.
- STDIO and Streamable HTTP transports.
- Tool discovery, input schemas, and execution.
- MCP debugging and testing with MCP Inspector.
- Integrating MCP tools into LLM-powered applications.
- Connecting external tools and third-party MCP servers.
- Python package development and distribution.
- Gateway-based tool orchestration.
- Docker-based application packaging and deployment.

## Repository Status

**Active Development**

This repository is continuously evolving as new MCP concepts, integrations, and implementation patterns are explored and developed. Some chapters are experimental or under development.

## About

**Milan Rai**

BSc (Hons) Computing | AI/ML & Backend Development

- **GitHub:** [milanrai14](https://github.com/milanrai14)
- **Repository:** [Model Context Protocol](https://github.com/milanrai14/Model-Context-Protocol)

---

**Building practical foundations for AI applications through tools, integrations, and agentic systems.**
