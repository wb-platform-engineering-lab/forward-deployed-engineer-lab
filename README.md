# Forward Deployed Engineer Lab

![Anthropic](https://img.shields.io/badge/Powered%20by-Claude-orange)
![Python](https://img.shields.io/badge/Python-3.11%2B-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-0.110%2B-green)
![Phases](https://img.shields.io/badge/Phases-10-purple)
![Pattern](https://img.shields.io/badge/Pattern-FDE%20Engagement-red)

> **From zero to production-grade AI engineering — the way Anthropic Forward Deployed Engineers do it.**

---

## The Scenario

You just joined Anthropic as a **Forward Deployed Engineer (FDE)**. Your first engagement: **SupportFlow**, a B2B SaaS company with 500 enterprise customers, processing 12,000 support tickets per day.

Their support team is drowning. Average ticket resolution time is 4.2 hours. Customer satisfaction scores are dropping. Their CTO heard about Claude and wants to know: *"Can AI actually fix this?"*

Your job is to go on-site, understand their system, and build AI-powered solutions that their engineers can own and maintain. You're not just building a demo — you're building production-grade integrations that last.

---

## The Architecture Journey

```
Phase 0   → Meet the customer (understand the existing system)
Phase 1   → First integration (Claude API foundations)
Phase 2   → Conversation layer (chat, streaming, context management)
Phase 3   → Tool use & agents (function calling, agentic loops)
Phase 4   → Knowledge base (RAG, document processing, embeddings)
Phase 5   → Evaluation (evals, red teaming, prompt testing)
Phase 6   → Production deployment (FastAPI, Docker, latency optimization)
Phase 7   → Advanced patterns (multi-agent, batch processing, computer use)
Phase 8   → Observability (logging, tracing, cost monitoring)
Phase 9   → Enterprise patterns (multi-tenant, rate limiting, compliance)
Phase 10  → Capstone (full FDE engagement simulation)
```

---

## Phases at a Glance

| Phase | Title | Key Skills | Daily Cost |
|-------|-------|-----------|-----------|
| [0](./phase-0-meet-the-customer/) | Meet the Customer | Python, FastAPI, API basics | $0 |
| 1 | Foundations | Claude API, prompting, stop reasons | <$1 |
| 2 | Conversation Layer | Streaming, context windows, chat UI | <$2 |
| 3 | Tool Use & Agents | Function calling, agentic loops | <$3 |
| 4 | Knowledge Base | RAG, embeddings, vector search | <$5 |
| 5 | Evaluation | Evals framework, red teaming | <$5 |
| 6 | Production Deployment | Docker, FastAPI, latency | <$2 |
| 7 | Advanced Patterns | Multi-agent, batch, computer use | <$10 |
| 8 | Observability | Logging, tracing, cost dashboards | <$3 |
| 9 | Enterprise Patterns | Multi-tenant, rate limiting, compliance | <$5 |
| 10 | Capstone | Full engagement simulation | <$15 |

---

## Prerequisites

### Tools
- Python 3.11+
- Docker & Docker Compose
- `uv` (recommended) or `pip`
- An Anthropic API key → [console.anthropic.com](https://console.anthropic.com)

### Skills assumed
- Basic Python (functions, classes, async/await)
- Basic HTTP / REST APIs
- Basic command line usage

### No prior AI/ML experience required.

---

## Quick Start

```bash
# Clone the repo
git clone https://github.com/wb-platform-engineering-lab/forward-deployed-engineer-lab
cd forward-deployed-engineer-lab

# Set your API key
export ANTHROPIC_API_KEY=sk-ant-...

# Run the customer's existing system
cd supportflow
docker compose up
```

---

## Repository Structure

```
forward-deployed-engineer-lab/
├── supportflow/                     # SupportFlow's existing system (the customer)
│   ├── src/
│   │   ├── routes/                  # API endpoints (tickets, users, reports)
│   │   ├── models/                  # Data models
│   │   └── services/                # Business logic (email, escalation, sla)
│   ├── data/                        # Sample ticket dataset (1,000 tickets)
│   ├── app.py                       # FastAPI entry point
│   ├── requirements.txt
│   └── docker-compose.yml
│
├── phase-0-meet-the-customer/       # Understand the system, make first API call
├── phase-1-foundations/             # Claude API core concepts
├── phase-2-conversation/            # Chat, streaming, context management
├── phase-3-tool-use/                # Function calling, agentic loops
├── phase-4-knowledge-base/          # RAG, embeddings, vector search
├── phase-5-evaluation/              # Evals, red teaming, prompt testing
├── phase-6-deployment/              # Production FastAPI + Docker
├── phase-7-advanced/                # Multi-agent, batch, computer use
├── phase-8-observability/           # Logging, tracing, cost monitoring
├── phase-9-enterprise/              # Multi-tenant, compliance, rate limiting
├── phase-10-capstone/               # Full FDE engagement simulation
│
└── README.md
```

---

## What is a Forward Deployed Engineer?

An FDE at Anthropic sits at the intersection of sales engineering, solutions architecture, and software engineering. You:

- **Go on-site** with enterprise customers (or work closely remotely)
- **Understand their existing systems** before writing a single line of AI code
- **Build production integrations** — not demos, not prototypes
- **Transfer knowledge** so the customer's team can own and extend what you built
- **Feed insights back** to Anthropic product and research teams

This lab teaches you to think and build like an FDE — starting with the customer's problem, not the technology.

---

## Anthropic Certifications Coverage

| Certification | Phases Covered |
|--------------|---------------|
| Anthropic Certified Architect | 0, 1, 2, 3, 4, 5 |
| Anthropic Certified Engineer | 6, 7, 8 |
| Anthropic Certified Enterprise Architect | 9, 10 |

---

## Cost Control

All phases are designed to stay under $15/day total. Key practices:
- Use `claude-haiku-4-5` for development and testing
- Switch to `claude-sonnet-4-6` for production-grade quality checks
- Use `claude-opus-4-6` only for capstone and complex reasoning tasks
- Always set `max_tokens` to avoid runaway costs

---

*Built with the same methodology used in the [cloud-migration-lab-aws](../cloud-migration-lab-aws) — progressive phases, real scenarios, production-grade outputs.*
