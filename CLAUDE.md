# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a **self-hosted search and RAG architecture** for Klinisk Farmakologisk Afdeling (KFA) at Bispebjerg Hospital. The system enables pharmacologists to search previous advisory responses ("rådgivningssvar") and synthesize answers from multiple knowledge sources.

## Architecture Variants

The system is designed with three variants that build on each other:

- **Variant A** — Semantic vector search only (no LLM). Queries are embedded and matched against previous advisory responses in Qdrant. Returns metadata, relevance scores, and text excerpts. No data leaves the server.
- **Variant B** — Adds LLM answer generation (Anthropic Claude API) on top of Variant A's search results.
- **Variant C** (recommended, currently being built) — Combined platform with two panels:
  - **Left panel**: LLM-synthesized answer from (1) authoritative websites via local Qdrant and (2) scientific articles via Elicit API. Uses Claude API. Color-coded citations [A], [V].
  - **Right panel**: Previous advisory responses as simple search results with quotes — no LLM synthesis. Sensitive data stays internal. Color-coded [R].

**Important**: Rådgivningssvar (advisory responses) are sensitive and must NEVER be sent to an external LLM. They are only displayed as search results with direct quotes.

## Running the Mockup

```bash
cd mockup
pip install -r requirements.txt
streamlit run app.py
```

For server deployment: `python -m streamlit run app.py --server.port 8501 --server.address 0.0.0.0`

## Project Structure

```
mockup/
├── app.py                      # Streamlit UI — two-panel layout
├── requirements.txt
├── sources/
│   ├── authoritative.py        # [A] Authoritative websites (hardcoded → Qdrant)
│   ├── articles.py             # [V] Scientific articles (hardcoded → Elicit API)
│   └── advisory.py             # [R] Previous advisory responses (hardcoded → Qdrant)
└── llm/
    └── synthesizer.py          # LLM synthesis (hardcoded → Claude API)
```

Each source module has a `search(query: str)` function with a consistent return format. The synthesizer only receives authoritative + article results, never advisory data.

## Tech Stack

- **Language**: Python
- **UI prototype**: Streamlit (two-panel layout)
- **Vector database**: Qdrant (Docker, Apache 2.0)
- **Embedding model**: `intfloat/multilingual-e5-large` (local, 1024-dim) — prefix `"passage: "` for docs, `"query: "` for queries
- **LLM**: Anthropic Claude API (`claude-sonnet-4-20250514`)
- **Scientific search**: Elicit API (Enterprise plan)
- **Web crawler**: scrapy or BeautifulSoup + cron
- **Key packages**: `anthropic`, `qdrant-client`, `sentence-transformers`, `httpx`

## Key Domain Concepts

- **Rådgivningssvar**: Clinical advisory responses with structured format (inquiry, clinical context, assessment, recommendation)
- **Qdrant collection**: `klinisk_farmakologi` with payload: `titel`, `kategori`, `dato`, `dokument_id`, `dokument_url`, `uddrag`
- **Source tags**: [A] = authoritative (blue #2C5F8A), [V] = scientific (orange #9B6B2F), [R] = advisory (green #1B6B4A)
- **Anonymization**: Advisory responses may contain patient data — consider pseudonymization before ingest

## Infrastructure

- Ubuntu 22.04+, 16–32 GB RAM, 4+ CPU cores, 100 GB SSD, no GPU required
- Qdrant and API internal-only (firewall)
- LUKS disk encryption, TLS via nginx reverse proxy
- Auth: OAuth / Active Directory

## Language

Documentation and domain terminology are in **Danish**. Code comments and variable names use Danish terms. Maintain Danish for user-facing text and domain-specific naming.
