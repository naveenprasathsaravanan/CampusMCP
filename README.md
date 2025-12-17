# CampusMCP

> **CampusMCP is an MCP-based academic context server that allows Claude AI to securely access and reason over college-specific resources stored in GitHub.**

---

## 🚀 Overview

CampusMCP solves a major problem faced by college students:  
AI tools provide generic answers without understanding college-specific syllabus, lab manuals, or previous year question papers.

Using the **Model Context Protocol (MCP)**, CampusMCP exposes verified academic resources as AI-readable tools, enabling Claude to generate **grounded, accurate, and syllabus-aware responses**.

---

## 🧠 Architecture

Student Query
↓
Claude Desktop (Local AI)
↓
MCP Tool Invocation
↓
CampusMCP Server
↓
GitHub Academic Resources
↓
Claude Generates Grounded Answer

yaml
Copy code

---

## 🔌 MCP Tools Provided

| Tool | Purpose |
|----|-------|
| list_resources | List available academic files |
| search_resource | Search keywords across resources |
| get_resource_content | Fetch full academic content |
| summarize_resource | Provide short summaries |

---

## 📂 Academic Resource Source

Academic materials are stored in a **separate GitHub repository**:

🔗 https://github.com/naveenprasathsaravanan/campus_resources

Example structure:
campus_resources/
├── cse/os/
│ ├── lab_manual.txt
│ ├── pyq_2023.txt
│ └── placement_os.txt
└── common/
└── aptitude.txt

yaml
Copy code

---

## 🔐 Access Control

- API-key based authorization
- Prevents unauthorized access
- MCP server acts as the security gatekeeper

---

## 🧰 Tech Stack

- Claude Desktop (Local AI Client)
- Model Context Protocol (MCP)
- Python
- uv (Python package manager)
- GitHub (Academic resource storage)

All components are **100% free**.

---

## ⚙️ Setup Instructions

```bash
uv init
uv add mcp requests
uv run mcp install server.py
Restart Claude Desktop after installation.

🧪 Example Usage
Ask Claude:

sql
Copy code
Explain deadlock questions from previous year OS papers.
Claude will dynamically fetch verified content via MCP before answering.

🎓 Use Cases
Exam preparation using PYQs

Lab experiment understanding

Placement preparation

First-year student guidance

Faculty-curated AI learning

🏆 Innovation Highlights
Uses MCP instead of fine-tuning

Eliminates AI hallucination

AI-agnostic and future-proof

Zero-cost infrastructure

Reusable across colleges

👤 Author
Naveen Prasath
GitHub: https://github.com/naveenprasathsaravanan

📄 License
This project is intended for educational and academic use.
