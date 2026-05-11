
# Resume Assistant AI

An intelligent, self-improving CV and cover letter generator powered by a multi-agent AI system. The system learns from every correction and review cycle to produce increasingly tailored, high-quality job application documents.

## What It Does

Given a job description, the system autonomously:

1. Analyses the job description and extracts requirements
2. Researches the target company using live web search
3. Retrieves the candidate's profile, previous CVs, and cover letters from a knowledge base
4. Writes a tailored CV section-by-section with expert review after each section
5. Writes a tailored cover letter with the same review-and-approve loop
6. Compiles the final approved documents into a complete application package

The system never asks the user for their background or experience — all candidate knowledge is stored and retrieved automatically.

## How It Learns

Every correction and approved revision is stored back into the knowledge base. The system uses past CVs, cover letters, and feedback to continuously refine its output over time, so each new application benefits from everything it has learned before.

## Architecture

```
resume_assistant_ai/
├── main.py                     # Entry point — serves the AgentOS app
├── agents/                     # Specialist agents
│   ├── cv.py                   # CV writer agent
│   ├── cover_letter.py         # Cover letter writer agent
│   ├── job_requirements.py     # JD extraction and analysis
│   ├── company_reasearcher.py  # Live company research (Brave Search)
│   ├── recruiter.py            # Recruiter-perspective reviewer
│   ├── recommendations.py      # Recommendations evaluator
│   ├── knowledge_agent.py      # Profile, CV, and cover letter knowledge retrieval
│   └── candidate_information.py
├── teams/
│   ├── cv_team.py              # Orchestration team (coordinator + all agents)
│   ├── review_team.py          # Review team (recruiter + recommendations agents)
│   └── knowledge_team.py       # Knowledge retrieval team
├── workflows/
│   ├── orchestration.py        # Full application workflow
│   ├── agent.py                # Workflow agent
│   └── steps/                  # Individual workflow steps
│       ├── jd_extraction_step.py
│       ├── company_research_step.py
│       ├── knowledge_step.py
│       ├── cv_step.py
│       ├── cover_letter_step.py
│       └── review_step.py
├── config/
│   ├── llm.py                  # LLM model configuration (Azure OpenAI + DigitalOcean)
│   └── knowledge.py            # Knowledge base setup (embeddings + reranker)
├── knowledge/                  # Candidate knowledge base
│   ├── userinfo.txt            # Candidate profile
│   ├── cvs/                    # Previous CVs (used for learning)
│   └── cls/                    # Previous cover letters (used for learning)
└── skills/                     # CV section skill prompts
    ├── profile-summary/
    ├── core-competencies/
    ├── work-experience/
    ├── education/
    ├── key-achievements/
    └── cover-letter/
```

## Tech Stack

| Component | Technology |
|---|---|
| Agent framework | [Agno](https://github.com/agno-agi/agno) |
| Primary LLM | Azure OpenAI (GPT-5.4) |
| Reasoning LLM | DigitalOcean AI (OpenAI OSS 20B) |
| Embeddings | Azure OpenAI Embedder |
| Reranker | Cohere Rerank v4 |
| Web search | Brave Search API |
| Database | Agno DB (persistent memory + workflow history) |

## Getting Started

### Prerequisites

- Python 3.13+
- [uv](https://docs.astral.sh/uv/) (recommended) or pip

### Installation

```bash
git clone https://github.com/Mr-Macharia/resume_assistant_ai.git
cd resume_assistant_ai
uv sync
```

### Environment Variables

Copy the example env file and fill in your credentials:

```bash
cp .env.example .env
```

```env
BRAVE_API_KEY=
AZURE_OPENAI_API_KEY=
AZURE_OPENAI_ENDPOINT=
DIGITAL_OCEAN_MODEL_ACCESS_KEY=
CO_API_KEY=
```

### Run

```bash
uv run main.py
```

The agent UI will be available at `http://localhost:7777`.

## Usage

1. Open the agent UI in your browser
2. Paste a job description into the chat
3. The system will autonomously research, retrieve knowledge, and begin writing your CV section by section
4. Review each section and approve or request changes
5. Once all sections are approved, the complete CV and cover letter are compiled and presented

## Contributing

This project is personal and actively evolving. If you'd like to adapt it for your own use, fork the repo and update userinfo.txt and the documents in cvs and cls with your own profile.
