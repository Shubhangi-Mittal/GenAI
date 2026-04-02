# Multi-Agent AI Analytics System

Build an end-to-end, human-in-the-loop analytics system where four specialized agents collaborate on raw data, generate insights, and prepare executive-ready presentation content.

## What this starter gives you

- A 4-agent orchestration backbone:
  - `ManagerAgent`
  - `AnalystAgent`
  - `SearchAgent`
  - `VisualizationAgent`
- Dataset-agnostic configuration driven by `config/datasets/*.json`
- Human checkpoints that pause execution for approval or follow-up questions
- Event streaming designed for a live group-chat UI
- A lightweight RAG pipeline with pluggable local LLM support
- A delivery plan optimized for a 2-week student/startup sprint

## Architecture

```text
Raw files / CSV / XLSX / PDFs
        |
        v
 Document ingestion -> chunking -> embeddings -> vector store
        |                                 |
        +------------- RAG ---------------+
                          |
                          v
                 ManagerAgent runtime
            /          |          |       \
           v           v          v        v
      Analyst      Search     Visualization Human checkpoint
           \           |          /             ^
            +----------+---------+--------------+
                          |
                          v
          executive summary + chart specs + slide outline
                          |
                          v
             PowerPoint generator / analyst review loop
```

## Why this fits your constraints

- No Anthropic/Groq/OpenAI dependency is required.
- The code is structured to work with local models via `llama.cpp`, `Ollama`, or any self-hosted inference server.
- RAG is a first-class concept: agents ground answers in retrieved context and shared run memory.
- The dataset can be swapped by updating configuration instead of rewriting business logic.

## Recommended stack

- Backend: Python + FastAPI
- UI: simple HTML/JS first, React later if needed
- Local LLM: `llama.cpp` server or `Ollama`
- Embeddings: local sentence-transformer model
- Vector DB:
  - MVP: in-memory cosine similarity
  - Upgrade: FAISS or Chroma
- PPT generation: `python-pptx`

## Project layout

```text
app/
  agents/         # 4 specialized agents + base contract
  orchestration/  # runtime, event bus, checkpoint flow
  rag/            # ingestion, chunking, embeddings, retrieval
  outputs/        # slide outline and ppt generation contracts
  web/            # FastAPI app and static UI
config/
  datasets/       # 2-line dataset switching lives here
docs/             # delivery plan and architecture notes
tests/            # small runtime tests
```

## Dataset switching

Edit only these two values in `config/datasets/ad_revenue.json` or `config/datasets/customer_spend.json`:

1. `data_paths`
2. `business_goal`

Everything else stays generic.

## Quick start

1. Create a virtual environment.
2. Install dependencies:

```bash
pip install -e .
```

3. Run the app:

```bash
uvicorn app.web.main:app --reload
```

4. Open:

```text
http://127.0.0.1:8000
```

## Example flow

1. User selects dataset config.
2. Manager creates a plan and broadcasts tasks.
3. Analyst profiles data and drafts hypotheses.
4. Search agent retrieves supporting evidence from uploaded docs and prior run notes.
5. Visualization agent proposes charts and slide-ready visuals.
6. Manager pauses at checkpoint for user approval.
7. User asks follow-ups or approves.
8. Runtime loops until final executive narrative and slide outline are ready.

## 2-week delivery plan

See [docs/two_week_plan.md](/Users/shubhangimittal/Desktop/ISEGENAI/docs/two_week_plan.md).

## Important implementation note

This repo includes a working orchestration skeleton and a lightweight RAG implementation. You still need to plug in your chosen local model backend and real file loaders for production-quality results.
