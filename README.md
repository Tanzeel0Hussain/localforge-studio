# LocalForge Studio

**Offline-first multi-agent coding and security audit studio powered by local LLMs (DeepSeek-R1:14B, Ollama).**

Built under **Tanzeel Security Labs**, LocalForge Studio solves the **Agentic Trust** problem in AI-assisted software engineering—ensuring AI-generated code is verified, sandboxed, and audited locally without sending proprietary code to third-party cloud APIs.

## Architecture

- `apps/web`: Frontend UI, collapsible `<think>` viewer & diff approval
- `packages/core-engine`: Repository scanner, AST context builder & multi-agent loop
- `packages/model-adapter`: FastAPI connector for local Ollama / DeepSeek-R1:14B
- `packages/sandbox`: Isolated Docker execution environment for untrusted code
- `infra/docker`: Hardened sandbox Dockerfiles & compose configs
- `docs`: Research benchmarks & architecture notes

## Prerequisites

- **Linux / macOS / WSL2**
- **Ollama** with `deepseek-r1:14b` (`ollama pull deepseek-r1:14b`)
- **Python 3.11+**, **Node.js 20+**, **pnpm 9+**, and **Docker**

## Quickstart

    git clone [https://github.com/Tanzeel0Hussain/localforge-studio.git](https://github.com/Tanzeel0Hussain/localforge-studio.git)
    cd localforge-studio
    cp .env.example .env

    cd packages/model-adapter
    python3 -m venv .venv && source .venv/bin/activate
    pip install -r requirements.txt
    uvicorn src.main:app --reload --port 8000

## Contributing & Security

- Read [CONTRIBUTING.md](CONTRIBUTING.md) and [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) before opening a Pull Request.
- Report security issues privately via [SECURITY.md](SECURITY.md).
- Licensed under the [MIT License](LICENSE).
