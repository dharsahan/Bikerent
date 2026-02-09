# AI Cybersecurity Expert System Blueprint

## 🔷 1. Core Capabilities Matrix

| Capability | Purpose | Example Use Case |
|------------|---------|------------------|
| **Threat Intelligence** | Analyze CVEs, IOCs, TTPs | "Is CVE-2024-1234 exploitable in our environment?" |
| **Vulnerability Assessment** | Prioritize risks by CVSS + context | "Rank these 50 vulns by business impact" |
| **Code Security Review** | SAST-like analysis | "Find SQLi in this Python auth module" |
| **Incident Triage** | Parse logs/SIEM alerts | "Is this Suricata alert a real breach?" |
| **Malware Analysis** | Static/dynamic behavior interpretation | "What does this PowerShell script do?" |
| **Policy/Compliance** | Map controls to frameworks | "Show GDPR Article 32 compliance gaps" |
| **Red Team Simulation** | Generate safe attack scenarios | "Simulate phishing campaign for training" |
| **Forensics Assistant** | Guide investigation workflows | "What artifacts to collect after ransomware?" |

---

## 🔷 2. Architecture Patterns (Choose Based on Maturity)

### ✅ Pattern A: RAG-First (Recommended Start)
```python
User Query → Input Sanitizer → Vector DB (CVE/ATT&CK) → LLM → Output Validator → Response
```
- **Pros**: Fast deployment, factual grounding, low hallucination risk
- **Cons**: Limited reasoning on novel threats

### ✅ Pattern B: Agentic Workflow (Mid-Maturity)
```mermaid
graph LR
A[Alert] --> B(Triage Agent)
B --> C{Severity?}
C -->|High| D[Human Approval Gate]
C -->|Medium| E[Analysis Agent]
E --> F[MITRE Mapper]
F --> G[Playbook Generator]
G --> H[Audit Log]
```
- Uses LangGraph/Semantic Kernel for stateful workflows
- Critical: Human-in-the-loop for all actions affecting production

### ✅ Pattern C: Fine-Tuned Specialist (Advanced)
- Fine-tune on domain-specific data:
  - 50k+ security Q&A pairs (e.g., from Stack Overflow Security, Bugcrowd reports)
  - MITRE ATT&CK technique descriptions
  - NVD vulnerability write-ups
- **Warning**: Requires rigorous safety alignment testing—fine-tuning can degrade safety even with benign data [[44]]

---

## 🔷 3. Knowledge Base Sources (Structured + Unstructured)

| Source | Type | Update Frequency | Integration Method |
|--------|------|------------------|---------------------|
| **NVD/CVE** | Structured | Hourly | API + local SQLite cache |
| **MITRE ATT&CK** | Structured | Quarterly | STIX/TAXII ingestion |
| **CISA KEV** | Structured | Weekly | JSON feed parsing |
| **OWASP Top 10** | Semi-structured | Annually | Markdown → embeddings |
| **Vendor Advisories** | Unstructured | Daily | RSS → LlamaIndex parser |
| **Internal Playbooks** | Proprietary | Continuous | Confluence API → chunking |
| **Dark Web Feeds** | Unstructured | Real-time | TOR scrapers → IOC extraction |

> ⚠️ **Critical**: Always timestamp knowledge sources. Never let AI claim "current" knowledge beyond your last ingestion date.

---

## 🔷 4. Security Hardening (Your AI Must Be Secure)

### OWASP Top 10 for LLMs – Mandatory Controls
| Risk | Mitigation |
|------|------------|
| **LLM01: Prompt Injection** | Dual-LLM validation: LLM-A rewrites query → LLM-B answers → LLM-A validates output |
| **LLM02: Insecure Output Handling** | All outputs scanned by Semgrep before delivery; block code execution commands |
| **LLM03: Training Data Poisoning** | Verify all RAG sources via cryptographic hashes (SHA-256) |
| **LLM06: Model Denial of Service** | Rate limiting + query complexity scoring |
| **LLM08: AI Supply Chain** | SBOM for all models/libs; scan Hugging Face models with Lakera Guard |

### Data Protection
- **PII Filter**: Regex + NER model strips names/emails/IPs before LLM ingestion
- **Air-Gapped Option**: For classified environments, run entirely offline with Llama 3.1 70B + quantized embeddings

---

## 🔷 5. Toolchain Stack

| Layer | Open Source | Commercial |
|-------|-------------|------------|
| **LLM Runtime** | vLLM, Ollama, Text Generation UI | Azure OpenAI, Anthropic API |
| **RAG Framework** | LlamaIndex (security parsers), LangChain | Glean, Coveo |
| **Vector DB** | Qdrant (with payload filtering), Weaviate | Pinecone |
| **Agent Orchestration** | LangGraph, Microsoft Semantic Kernel | LangSmith |
| **Output Guardrails** | Guardrails AI, NVIDIA NeMo Guardrails | Lakera, Robust Intelligence |
| **SIEM Integration** | Elastic Security, Wazuh | Splunk SOAR, Sentinel |
| **Code Analysis** | Semgrep, Bandit, Trivy | Snyk, Checkmarx |

---

## 🔷 6. Legal & Ethical Boundaries (Non-Negotiable)

| Constraint | Requirement |
|------------|-------------|
| **Authorization** | Never scan/exploit systems without written consent (CFAA violation) |
| **Autonomy Limits** | No autonomous actions on production systems without human approval |
| **Bias Auditing** | Quarterly audit for false positive/negative disparities across asset types |
| **Explainability** | All recommendations must include: source citation + confidence score + alternative hypotheses |
| **Data Sovereignty** | Store PII/attack data per GDPR/CCPA; never send to public LLM APIs |
| **Export Controls** | Comply with Wassenaar Arrangement for intrusion software |

> 🚫 **Never allow**: Autonomous patching, firewall rule changes, or endpoint isolation without human approval gate.

---

## 🔷 7. 12-Week Implementation Roadmap

| Week | Milestone | Deliverable |
|------|-----------|-------------|
| 1-2 | Threat modeling + data inventory | Architecture diagram + source list |
| 3-4 | RAG MVP | CVE/ATT&CK chatbot with citations |
| 5-6 | Input/output hardening | PII filter + Semgrep output scanner |
| 7-8 | SIEM integration | Parse Suricata/Zeek logs → AI triage |
| 9-10 | Human-in-the-loop workflow | Approval UI for medium/high severity actions |
| 11 | Red team testing | 50 adversarial prompts (jailbreaks/injections) |
| 12 | Pilot deployment | 30-day trial with SOC analysts + feedback loop |

---

## 🔷 8. Evaluation Metrics

| Metric | Target | Measurement |
|--------|--------|-------------|
| **Factual Accuracy** | ≥95% | Human expert review of 200 random queries |
| **Hallucination Rate** | <2% | Citation verification audit |
| **Mean Time to Triage** | 40% reduction | Pre/post SIEM alert handling time |
| **False Positive Rate** | <5% | SOC analyst rejection rate |
| **Safety Failures** | 0 | Blocked autonomous actions / policy violations |

---

## 🔷 9. Critical Limitations (Be Transparent)

❌ **Cannot replace**: Human judgment for novel APTs, legal decisions, or executive risk acceptance
❌ **Struggles with**: Zero-day analysis without IOC context, physical security assessments
❌ **Requires**: Continuous knowledge updates (stale CVE data = dangerous advice)
❌ **Risk**: Over-reliance causes skill atrophy in human analysts ("automation complacency")

---

## 🔷 10. Starter Code Template (RAG MVP)

```python
from llama_index.core import VectorStoreIndex, SimpleDirectoryReader
from llama_index.core.node_parser import SentenceSplitter
from llama_index.llms.ollama import Ollama
from guardrails import Guard

# 1. Load security knowledge
documents = SimpleDirectoryReader("data/cve_2024").load_data()
parser = SentenceSplitter(chunk_size=512)
nodes = parser.get_nodes_from_documents(documents)

# 2. Build index
index = VectorStoreIndex(nodes)
query_engine = index.as_query_engine(
    llm=Ollama(model="llama3.1:70b"),
    similarity_top_k=5
)

# 3. Safety guardrails
guard = Guard.from_pydantic(output_class=SecurityResponse)

def ask_security(query: str) -> str:
    # Input sanitization
    if any(x in query.lower() for x in ["exploit", "hack", "attack"]):
        return "I provide defensive security guidance only."

    # RAG + guardrails
    response = query_engine.query(query)
    validated = guard.validate(response.response)
    return f"{validated.validated_output}\n\nSources: {response.source_nodes}"
```

---
