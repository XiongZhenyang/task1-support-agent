# Task 1: Foundation Patterns (20 points)
**Covers:** Chapter 1 (Prompt Chaining), Chapters 2–4 (Routing, Parallelization, Reflection)

## Scenario
You are building an **automated customer support ticket processor** for a fictional company. The system receives incoming support messages and must: classify them, process them through the appropriate pipeline, extract structured information in parallel, and self-check output quality before returning a final response.

## What You Need to Build
### 1. Prompt Chaining (sequential pipeline)
Build a chain of **at least 3** LLM calls where each step's output feeds into the next:
1. **Preprocessing** — clean and normalize the raw user message
2. **Classification** — determine the ticket category and extract key entities
3. **Response generation** — produce a draft reply based on structured data

### 2. Routing (dynamic branching)
After classification, route the ticket to one of **at least 3** specialized branches:
- Technical issue → troubleshooting steps
- Billing/refund → policy & refund check
- General inquiry → FAQ response
- Complaint/escalation → empathetic reply

### 3. Parallelization (concurrent sub-tasks)
Run **at least 2** tasks at the same time with `asyncio.gather()`:
- Sentiment analysis
- Keyword & entity extraction

### 4. Reflection (self-improvement loop)
- Generate draft response
- Evaluate tone / completeness / accuracy
- Revise and output improved version

## Deliverables
1. Working Python application
2. README.md with setup & example output
3. Git repo with `main` / `develop` branches
4. Console logs showing all four patterns