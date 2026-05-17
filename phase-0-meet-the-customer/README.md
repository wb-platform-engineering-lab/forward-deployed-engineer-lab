# Phase 0 — Meet the Customer

> **Skills introduced:** Python, FastAPI, Anthropic SDK, basic API calls, structured prompting
> **Daily cost:** $0 (local) + <$0.10 (Claude API calls for exercises)
> **Time to complete:** 2–3 hours

---

## The Situation

You just landed your first FDE engagement. SupportFlow processes 12,000 customer support tickets per day across 500 enterprise customers. Their support team of 15 agents is completely overwhelmed.

Current state:
- Average resolution time: **4.2 hours**
- Tickets with no category assigned: **100%** (manual triage only)
- Tickets with no owner assigned: **100%** (agents pull from a shared queue)
- Customer satisfaction score: **dropping**

Their CTO's ask: *"Can Claude actually help us, or is this just a demo?"*

Your job in Phase 0 is to answer that question — not with a pitch, but with working code.

---

## What You'll Build

By the end of this phase you will have:

1. The SupportFlow system running locally with 10 real-ish sample tickets
2. Made your first Claude API call with real ticket data
3. Built a batch triage pipeline that classifies the entire queue
4. Updated the system with AI-generated categories
5. Produced a triage report you could show the customer

This is a complete, shippable Day 1 deliverable.

---

## Architecture

```
┌─────────────────────────────────────────┐
│           SupportFlow API               │
│         (FastAPI, port 8000)            │
│                                         │
│  GET /tickets      ← list open queue    │
│  GET /tickets/:id  ← read one ticket    │
│  PATCH /tickets/:id ← update category  │
│  GET /stats        ← queue summary     │
└──────────────┬──────────────────────────┘
               │
               │  exercise_3_triage_the_queue.py
               ▼
┌─────────────────────────────────────────┐
│           Triage Pipeline               │
│                                         │
│  for each ticket:                       │
│    1. fetch ticket body                 │
│    2. send to Claude Haiku              │
│    3. parse JSON classification         │
│    4. PATCH category back to API        │
└──────────────┬──────────────────────────┘
               │
               ▼
┌─────────────────────────────────────────┐
│           Claude Haiku API              │
│  input: ticket subject + body           │
│  output: { category, team, urgency,     │
│            confidence }                 │
└─────────────────────────────────────────┘
```

---

## Setup

### 1. API Key

```bash
export ANTHROPIC_API_KEY=sk-ant-...
```

Get your key at [console.anthropic.com](https://console.anthropic.com).

### 2. Run SupportFlow

```bash
cd supportflow
docker compose up
```

Verify it's running:
```bash
curl http://localhost:8000/
# {"service":"SupportFlow API","version":"2.3.1","tickets_today":10}
```

### 3. Install Python dependencies

```bash
# With uv (recommended)
uv venv && uv pip install anthropic httpx

# Or with pip
pip install anthropic httpx
```

---

## Challenges

### Challenge 1 — Understand the System
**File:** `exercises/exercise_1_explore_the_system.py`

Before writing any AI code, explore SupportFlow as an FDE would on Day 1.

```bash
python exercises/exercise_1_explore_the_system.py
```

**Expected output:**
```
Stats: {'total': 10, 'by_priority': {'critical': 4, 'low': 3, 'high': 3}, ...
        'uncategorized': 10}

Critical tickets: 4
  [TKT-001] Login failing for all users after password policy change
  [TKT-004] Billing charge discrepancy - overcharged by $2,400
  ...

Daily tickets        : 12,000
Total triage time    : 600 hours/day
Hours per agent/day  : 40.0 hours (just for triage!)
```

**Discovery questions to answer:**
- What percentage of tickets are uncategorized?
- What is the daily cost of manual triage in agent-hours?
- What categories would you propose for this system?

---

### Challenge 2 — First Claude API Call
**File:** `exercises/exercise_2_first_claude_call.py`

Make your first Claude API call with real ticket data. Understand the response structure before adding complexity.

```bash
python exercises/exercise_2_first_claude_call.py
```

**Expected output:**
```
Challenge 1: Minimal API call
  id          : msg_01ABC...
  model       : claude-haiku-4-5-20251001
  stop_reason : end_turn
  input_tokens : 42
  output_tokens: 18

Challenge 2: System prompt for structured output
  Category assigned: billing

Challenge 3: Full ticket analysis as JSON
  category: billing
  team: billing
  urgency_reason: Customer claims unauthorized charges with legal team involved
  suggested_action: Pull invoice records and escalate to billing manager immediately

Challenge 4: Cost awareness at scale
  Total daily cost    : $0.0096
  Monthly cost        : $0.29
```

---

### Challenge 3 — Triage the Queue
**File:** `exercises/exercise_3_triage_the_queue.py`

Process every open ticket through Claude and update SupportFlow. This is your Day 1 demo.

```bash
python exercises/exercise_3_triage_the_queue.py
```

**Expected output:**
```
Found 10 open tickets to classify.

Classifying TKT-001 — Login failing for all users...
  → authentication / engineering (confidence: 0.97)
Classifying TKT-002 — How do I export data to CSV?
  → howto / customer-success (confidence: 0.95)
...

Patched: 10 success, 0 failed

Tickets by category:
  authentication       2 tickets
  billing              2 tickets
  compliance           1 tickets
  ...

SUCCESS: Every ticket now has a category.
Before AI: 0% categorized. After AI: 100% categorized.
Time taken: < 60 seconds. Manual equivalent: ~30 minutes.
```

---

## Key Concepts Introduced

| Concept | Where | Why it matters |
|---------|-------|---------------|
| `client.messages.create()` | Exercise 2, Ch 1 | Core API call |
| `system` prompt | Exercise 2, Ch 2 | Controls output format |
| `stop_reason` | Exercise 2, Ch 1 | Know when Claude stopped |
| `usage.input_tokens` | Exercise 2, Ch 4 | Cost tracking |
| Structured JSON output | Exercise 2, Ch 3 | Machine-readable AI output |
| Batch processing | Exercise 3, Ch 1 | Scale beyond one call |
| Write-back pattern | Exercise 3, Ch 2 | AI output → system state |

---

## The FDE Mindset

Notice what we did NOT do in Phase 0:

- We didn't build a chatbot
- We didn't add a UI
- We didn't use RAG or embeddings
- We didn't write a custom agent

We solved a real, quantified pain point (10 agent-hours/day of triage) with the simplest possible Claude integration in one exercise file.

**FDE Rule #1:** Ship the smallest thing that creates real value. Build complexity only when the simple version fails.

---

## Cost Summary

| Operation | Tokens per ticket | Daily cost (12k tickets) |
|-----------|------------------|--------------------------|
| Classification (Haiku) | ~500 in / 150 out | ~$0.01 |
| Draft response (Sonnet) | ~800 in / 400 out | ~$0.34 |
| Summary report (Haiku) | ~300 in / 100 out | ~$0.003 |

**Phase 0 total:** < $0.10 for running all exercises

---

## Outcome

You've gone from "can AI help?" to a working pipeline that classifies 12,000 tickets/day for ~$0.30/month. That's a 10,000x cost reduction vs. hiring agents to do it manually.

You have a demo. You have numbers. You have a foundation.

---

[Back to main README](../README.md) | [Next: Phase 1 — Foundations →](../phase-1-foundations/)
