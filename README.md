# Automated Customer Support Ticket Processor
Task 1 - Foundation Patterns Implementation

## Overview
This project implements four core AI agent design patterns for an automated customer support system:
1. Prompt Chaining
2. Dynamic Routing
3. Parallel Task Execution
4. Self-Reflection Improvement

## Project Structure
- main.py: Core program logic
- task1.md: Original assignment requirements
- README.md: Project documentation

## How to Run
1. Open terminal in the project folder
2. Run the command:
```bash
python main.py



Features Implemented
Prompt Chaining
A sequential 3-step pipeline:
Message Preprocessing
Ticket Classification
Draft Response Generation
Dynamic Routing
Auto-routes tickets into 4 categories:
Technical Support
Billing / Refund
Complaint / Escalation
General Inquiry
Parallelization
Uses asyncio.gather() to run two tasks concurrently:
Sentiment Analysis
Entity Information Extraction
Reflection Loop
Self-evaluation and improvement:
Generates an initial draft response
Evaluates tone, completeness, and accuracy
Produces a more empathetic and complete final reply



Sample Output
[Step 1] Preprocessing message...
[Step 2] Classifying support ticket...
[Step 3] Generating draft response...

[Routing] Selected branch → Technical

[Parallel] Running concurrent sentiment & entity analysis...

[Reflection] Starting self-evaluation and revision
...

=====================================
✅ Final Customer Support Response
We are very sorry for the inconvenience...
=====================================