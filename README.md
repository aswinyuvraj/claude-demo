# Claude Demo – Local AI Coding Assistant

Claude Demo is an experimental, locally running AI coding assistant designed to understand, search, and interact with a software project.

It uses Large Language Models (LLMs), Retrieval-Augmented Generation (RAG), and agent-based workflows to help developers explore codebases and perform development tasks.

The project aims to build a lightweight, privacy-conscious coding assistant inspired by tools such as Claude Code.

## Features

- **Local LLM Integration:** Uses Ollama to run language models locally.
- **Codebase Understanding:** Uses semantic search to retrieve relevant code snippets.
- **RAG Pipeline:** Combines embeddings, vector storage, and retrieval for code-related queries.
- **File Operations:** Includes tools for reading, writing, and appending files.
- **Directory Management:** Supports listing directories and checking whether files exist.
- **Terminal Execution:** Includes tools for executing shell commands and running commands in specified directories.
- **Agent Architecture:** Uses LangChain to connect language models with tools.
- **Persistent Memory:** Uses a checkpointer to support conversation continuity.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| LangChain | Agent and tool orchestration |
| Ollama | Local LLM execution |
| Qwen3 | Language model |
| Nomic Embeddings | Text and code embeddings |
| ChromaDB | Vector database |
| RAG | Code retrieval and context generation |
| Poetry | Dependency and environment management |
| SQLite | Persistent agent state |

## Architecture

```text
             User Query
                 |
                 v
          LangChain Agent
                 |
        +--------+--------+
        |        |        |
        v        v        v
       RAG     File     Terminal
     Search    Tools      Tools
        |        |        |
        v        v        v
    ChromaDB  Project   Shell
              Files   Commands
        |
        v
   Retrieved Code
        |
        v
    Ollama + Qwen3
        |
        v
    Agent Response
```

## Project Structure

```text
Claude-Demo/
│
├── Claude_Demo/
│   ├── agent/
│   ├── tools/
│   ├── llm/
│   ├── rag/
│   ├── memory/
│   └── main.py
│
├── config.yaml
├── pyproject.toml
├── poetry.lock
├── .gitignore
└── README.md
```

*The structure above illustrates the main project components.*

## Getting Started

### Prerequisites

- Python 3.12
- Poetry
- Ollama
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/aswinyuvraj/claude-demo.git
cd claude-demo
```

### 2. Install Dependencies

```bash
poetry install
```

### 3. Install Local Models

Pull the required models using Ollama:

```bash
ollama pull qwen3:1.7b
ollama pull nomic-embed-text
```

### 4. Configure the Project

Update `config.yaml` with your local Ollama endpoint and model settings.

Example:

```yaml
llm:
  provider: ollama
  model: qwen3:1.7b

embeddings:
  provider: ollama
  model: nomic-embed-text

vector_store:
  provider: chroma

chromadb:
  persist_dir: .chromadb/
  collection_name: codebase
```

Configure the Ollama base URL according to your environment.

### 5. Run the Application

```bash
poetry run python -m Claude_Demo.main
```

## Current Development Status

This project is actively under development.

The current implementation includes local LLM integration, embedding generation, ChromaDB-based semantic retrieval, codebase search, agent architecture, file-operation tools, and terminal-operation tools.

Further work is focused on improving agent reliability, tool execution, code understanding, and safety.

## Future Improvements

- Improve code retrieval accuracy.
- Strengthen agent tool-calling reliability.
- Implement safer terminal execution.
- Improve project-level file modification workflows.
- Enhance persistent memory.
- Add automated code testing and verification.
- Improve agent planning and task execution.

## Project Goal

The long-term goal is to develop a capable local AI coding agent that can understand an existing codebase, plan development tasks, modify files, execute commands, and verify its changes.

---

**Built as a hands-on project to explore Generative AI, RAG systems, LLM agents, and AI-powered software development.**
