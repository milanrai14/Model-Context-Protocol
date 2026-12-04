#  Model Context Protocol

**Building, integrating, and deploying MCP servers and clients with Python.**

A hands-on engineering project exploring the **Model Context Protocol (MCP)** and its role in connecting AI applications with external tools and services. This repository covers the development of custom MCP servers, client integrations, third-party MCP services, Python package distribution, gateway orchestration, and containerized deployment.

The project follows a modular, chapter-based structure, with practical implementations using Python, FastMCP, LangChain, and Docker.

## Core Areas

| Area | Implementation |
|---|---|
| MCP Server Development | Building custom MCP servers using FastMCP |
| MCP Client Development | Connecting to servers using the official MCP Python SDK |
| Transport Protocols | STDIO and Streamable HTTP |
| LangChain Integration | Discovering and invoking MCP tools through LangChain |
| Third-Party Integrations | Connecting community MCP servers and Tavily |
| Python Packaging | Structuring and testing distributable Python packages |
| MCP Gateway | Exploring centralized tool orchestration |
| Containerization | Docker-based MCP application deployment |

## Technology Stack

**Languages:** Python, JavaScript

**MCP & AI:** MCP Python SDK, FastMCP, LangChain, LangGraph

**Package Management:** uv, pip, npm, PyPI

**External Integrations:** Tavily, Community MCP Servers

**Deployment:** Docker

## Project Architecture

```text
mcp-ii/
│
├── src/
│   └── mcp_ii/
│       ├── CH-1_CreateMCP/
│       │   ├── __init__.py
│       │   ├── 1_first_mcpserver_stdio.py
│       │   ├── 2_python_client.py
│       │   └── 3_langchain_client.py
│       │
│       ├── CH-2_HTTP_MCP/
│       │   ├── 1_http_mcp_server.py
│       │   └── 2_langchain_client.py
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
│       └── Notes/
│           └── MCP-Masterclass.png
│
├── pyproject.toml
├── uv.lock
├── .gitignore
├── package.json
├── .python-versio
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.11+
- [uv](https://docs.astral.sh/uv/)
- Node.js and npm (for JavaScript-related tooling)
- Docker (for containerization examples)

### Installation

**1. Clone the repository**

```bash
git clone https://github.com/milanrai14/mcp-ii.git
cd mcp-ii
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

```bash
python src/mcp_ii/CH-1_CreateMCP/1_first_mcpserver_stdio.py
```

Run the corresponding client separately to establish communication with the server.

## Key Engineering Concepts

Through practical implementations, this project explores:

- MCP architecture, lifecycle, and capability negotiation.
- Server-client communication and transport mechanisms.
- Tool discovery, schemas, and execution.
- Integrating MCP tools into LLM-powered applications.
- Connecting multiple external tool providers.
- Python package structure and distribution.
- Gateway-based tool orchestration.
- Docker-based application packaging and deployment.

## Repository Status

<badge color="success">Active Development</badge>

This repository is continuously evolving as new MCP concepts, integrations, and implementation patterns are explored and developed. Some chapters are experimental or under development.

## About

**Milan Rai**  
BSc (Hons) Computing | AI/ML & Backend Development

- GitHub: [milanrai14](https://github.com/milanrai14)
- Repository: [Model-Context-Protocol](https://github.com/milanrai14/Model-Context-Protocol.git)

---

**Building practical foundations for AI applications through tools, integrations, and agentic systems.**
