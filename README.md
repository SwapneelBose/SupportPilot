# SupportPilot — Multi-Agent Customer Support Automation
# Overview

SupportPilot is an **enterprise-grade multi-agent system** designed to automate customer support workflows from end to end. It ingests tickets, triages them, drafts responses, enhances them via Gemini, and produces analytics — all using tools, memory, context engineering, FastAPI deployment, and a full evaluation suite.

This project is built as a submission for the **Google AI Agents Capstone (Enterprise Agents Track)**.

---

# 1. Problem Statement

Customer support teams face significant challenges:

- High ticket volumes  
- Slow, inconsistent responses  
- Manual triage overhead  
- Repetitive queries  
- Lack of analytics  

These issues reduce customer satisfaction and increase operational burden.

---

# 2. Solution

SupportPilot solves this by using a **five-agent pipeline**:

1. **Ingestion Agent** – Reads and normalizes tickets  
2. **Triage Agent** – Assigns priority, category, summary  
3. **Reply Agent** – Drafts helpful, structured responses  
4. **Review Agent (Gemini Flash 2.0)** – Polishes replies to enterprise quality  
5. **Analytics Agent** – Generates insights across all tickets  

The result: *fast, consistent, accurate, and helpful customer responses*.

---

# 3. Why Agents?

SupportPilot uses multiple agentic patterns:

| Capability | Purpose |
|-----------|---------|
| Sequential agents | Transform raw tickets → polished replies |
| LLM tools | KB search, ticket I/O, metrics |
| Memory | Short-term sessions & long-term memory bank |
| Context engineering | Higher-quality triage and replies |
| Error recovery | JSON repair + retry |
| Evaluation agent | Structured scoring system |
| Deployment | Real API using FastAPI |

This demonstrates real-world enterprise AI workflows.

---

# 4. Architecture
  flowchart TD
    A[Ingestion Agent] --> B[Triage Agent]
    B --> C[Reply Agent]
    C --> D[Review Agent (Gemini)]
    D --> E[Analytics Agent]
    E --> F[(Processed Tickets CSV)]

supportpilot/
  ├─ src/
  │   ├─ agents/
  │   │   ├─ ingestion_agent.py
  │   │   ├─ triage_agent.py
  │   │   ├─ reply_agent.py
  │   │   ├─ review_agent_gemini.py
  │   │   └─ analytics_agent.py
  │   ├─ tools/
  │   │   ├─ tickets_io.py
  │   │   ├─ kb_io.py
  │   │   ├─ search.py
  │   │   └─ metrics.py
  │   ├─ utils/
  │   │   └─ json_repair.py
  │   ├─ memory/
  │   │   ├─ session_service.py
  │   │   └─ memory_bank.py
  │   ├─ evaluation/
  │   │   └─ evaluator.py
  │   └─ deployment/
  │       └─ api.py
  ├─ data/
  │   ├─ sample_tickets.csv
  │   └─ kb/faq.md
  ├─ outputs/
  │   └─ processed_tickets.csv
  ├─ tests/
  ├─ README.md
  ├─ requirements.txt
  └─ LICENSE

# Setup
python -m venv venv
venv\Scripts\activate  # Windows
pip install -r requirements.txt

# Set environment variable
  $env:GEMINI_API_KEY="your_key_here"

# Run 
  python -m src.main

# Output
  outputs/processed_tickets.csv


=== Running Evaluation on 3 tickets ===

Evaluating Ticket T1...
{
  "helpfulness": 9,
  "tone": 10,
  "accuracy": 10,
  "completeness": 8,
  "overall": 9
}

Evaluating Ticket T2...
{
  "helpfulness": 9,
  "tone": 10,
  "accuracy": 10,
  "completeness": 9,
  "overall": 9
}

Evaluating Ticket T3...
{
  "helpfulness": 10,
  "tone": 10,
  "accuracy": 10,
  "completeness": 10,
  "overall": 10
}

=== Evaluation Summary ===
{
  "helpfulness": 9.33,
  "tone": 10.00,
  "accuracy": 10.00,
  "completeness": 9.00,
  "overall": 9.33
}
