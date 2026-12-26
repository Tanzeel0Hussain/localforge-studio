# LocalForge Studio
Offline-first multi-agent coding and security audit studio powered by local LLMs (DeepSeek-R1, Ollama) under **Tanzeel Security Labs**.

## Architecture
- `apps/web`: Frontend UI & Diff Viewer
- `packages/core-engine`: Multi-Agent Orchestrator & Context Manager
- `packages/model-adapter`: Local LLM Connector (Ollama / DeepSeek-R1:14B)
- `packages/sandbox`: Isolated Code & Security Execution Environment
