# RBAC-Aware RAG System (Local LLM)

A fully local Retrieval-Augmented Generation system with Role-Based Access Control, powered by **Ollama (llama3.1:8b)**, **LangChain**, **FAISS**, and **HuggingFace Embeddings**.

> **Zero cloud APIs** — everything runs on your machine.


## Architecture

```
User Query → HuggingFace Embeddings → FAISS Vector Search (Top-5)
    → RBAC Access Filter → Secure Prompt Construction → Ollama LLM → Answer
```

RBAC filtering happens **before** the LLM — restricted documents never enter the prompt.

---

## Project Structure

```
RABC_RAG_SYSTEM/
├── document/
│   ├── finance/                  # Budget, earnings, expense policy
│   ├── legal/                    # NDA, compliance, vendor contracts
│   └── hr/                       # Handbook, leave policy, performance reviews
├── vectorstore/                  # FAISS index (auto-generated)
├── ingest.py                     # Document loading, chunking, embedding
├── retriever.py                  # FAISS search + RBAC filtering
├── rbac.py                       # Role-based access control logic
├── llm.py                        # Ollama LLM integration
├── main.py                       # CLI entry point
├── requirements.txt
└── README.md
```

---

## Prerequisites

- **Python 3.9+**
- **Ollama** installed and running — [https://ollama.com](https://ollama.com)

```bash
ollama pull mistral
```

---

## Setup & Installation

```bash
# 1. Clone or navigate to the project
cd RABC_RAG_SYSTEM

# 2. Install dependencies
pip install -r requirements.txt

# 3. Ingest documents into FAISS vector store
python ingest.py

# 4. Run the system
python main.py
```

---

## Usage

When you run `python main.py`, you will be prompted to enter:

1. **Role** — `admin`, `manager`, `employee`, or `auditor`
2. **User ID** — Required for `employee` role (e.g., `EMP001`)
3. **Query** — Your question about the documents

### Example

```
Enter role: manager
Enter user ID (if employee):
Enter query: What is the company budget for 2025?

** Answer:**
 The total approved budget for FY2025 is $48.7 million...
```

---

## User Roles & Permissions

| Role       | Finance | Legal     | HR        |
|------------|---------|-----------|-----------|
| `admin`    |   Full  | Full      |  Full     |
| `manager`  |   Full  | Summary   |  Full     |
| `employee` |   None  | None      |  Own Only |
| `auditor`  |   Full  | Full      |  None     |

### Access Levels

- **Full** — Complete access to all documents in the department
- **Summary** — Access only if the content contains summary-level information
- **Own Only** — Access restricted to documents containing the employee's own User ID
- **None** — No access; documents are filtered out before reaching the LLM

---

## Document Corpus

### Finance (3 documents)
- `budget_report_2025.txt` — Annual budget allocations and departmental spending
- `quarterly_earnings_q4.txt` — Q4 revenue, EBITDA, and financial metrics
- `expense_policy.txt` — Corporate expense reimbursement guidelines

### Legal (3 documents)
- `nda_template.txt` — Standard NDA terms and clauses
- `compliance_guidelines.txt` — SOX, GDPR, CCPA, FCPA compliance procedures
- `vendor_contract_terms.txt` — Vendor agreement boilerplate terms

### HR (3 documents)
- `employee_handbook.txt` — Company policies and code of conduct
- `leave_policy.txt` — PTO, sick leave, and parental leave rules
- `performance_review_process.txt` — Review cycles and evaluation criteria

---

## Security Features

- **Pre-LLM RBAC Filtering** — Restricted documents are removed before prompt construction
- **Secure Prompting** — LLM is instructed to answer ONLY from provided context
- **No Hallucination** — If no relevant data is found, the system returns "Access Restricted or No Data Found"
- **Row-Level Filtering** — Employees can only access their own HR records

---

## Configuration

| Setting | File | Default |
|---------|------|---------|
| LLM Model | `llm.py` | `mistral` |
| Chunk Size | `ingest.py` | `300` characters |
| Chunk Overlap | `ingest.py` | `50` characters |
| Top-K Results | `retriever.py` | `5` |

---

## Tech Stack

| Component | Technology |
|-----------|-----------|
| LLM | Ollama (Mistral) |
| Embeddings | HuggingFace (`all-MiniLM-L6-v2`) |
| Vector Store | FAISS |
| Framework | LangChain |
| Language | Python 3.9+ |

---

## Troubleshooting

| Error | Fix |
|-------|-----|
| `ModuleNotFoundError: No module named 'langchain'` | Run `pip install -r requirements.txt` |
| `ConnectionError: Cannot connect to Ollama` | Start Ollama with `ollama serve` |
| `Model not found` | Pull the model: `ollama pull mistral` |
| `No documents found` | Ensure `.txt` files exist in `document/finance/`, `document/legal/`, `document/hr/` |
