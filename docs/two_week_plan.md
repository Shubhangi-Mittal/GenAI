# 2-Week Build Plan

## Goal

Ship a demo-ready analytics copilot where four agents collaborate in a live UI, pause for human feedback, and produce executive presentation content grounded in uploaded material.

## Scope for week 1

### Day 1-2

- Finalize architecture and repo skeleton
- Implement runtime, event schema, and agent contracts
- Add dataset config switching

### Day 3-4

- Build ingestion for CSV, TXT, PDF, and XLSX
- Add embeddings + vector search
- Plug in local LLM backend

### Day 5-7

- Add basic live group chat UI
- Implement checkpoint/feedback loop
- Build executive summary and slide-outline generator

## Scope for week 2

### Day 8-10

- Add real chart generation and dataframe profiling
- Improve manager routing and retry logic
- Store run history and artifacts

### Day 11-12

- Generate `.pptx`
- Polish UX, labels, progress states, and approvals
- Add demo datasets and benchmark prompts

### Day 13-14

- Test with 2 dataset domains
- Tighten prompt contracts and evaluation rubric
- Record demo and prepare backup flows

## Recommended ownership split

- Person 1: orchestration + manager + backend endpoints
- Person 2: ingestion + RAG + local model integration
- Person 3: visualization + slide generation
- Person 4: live UI + checkpoint interactions

## Non-negotiable MVP cuts

If time gets tight, keep:

- One local model backend
- TXT/CSV ingest first
- Slide outline before true PowerPoint export
- One checkpoint loop
- One polished demo dataset

Cut or delay:

- Complex memory
- Multi-user auth
- Fancy dashboards
- Autonomous web browsing
- Heavy agent planning graphs
