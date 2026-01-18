-- Document Fact Verification Web App:

A web-based Fact-Checking application that automatically extracts factual claims from PDF documents, verifies them against live web data, and flags each claim as Verified, Inaccurate, or False.

This tool is designed to act as a validation layer between content drafts and publication, helping identify outdated statistics, misinformation, and unsupported claims.

-- Objective:

The app performs three core tasks:

Extract factual claims (statistics, dates, financial figures, technical specifications) from uploaded PDF documents.

Verify each claim using live web search results.

Report the verification status of every claim with a short explanation and cited sources.

-- How It Works:
PDF Upload
   ↓
Text Extraction (PyPDFLoader)
   ↓
Claim Extraction (LLM – structured prompt)
   ↓
Live Web Search (Tavily API)
   ↓
Claim Verification (LLM + evidence)
   ↓
Verification Report


The system uses a two-stage LLM pipeline:

Stage 1: Identifies verifiable factual claims from the document.

Stage 2: Cross-checks each claim using real-time web evidence and classifies it as Verified, Inaccurate, or False.

-- Tech Stack:

Frontend / UI: Streamlit

Backend Logic: Python

LLM Framework: LangChain

LLM Provider: Groq (LLaMA-3.1-8B-Instant)

Web Search: Tavily API

PDF Parsing: PyPDFLoader

-- Features:

Drag-and-drop PDF upload

Automatic claim extraction

Live web-based fact verification

Clear claim-by-claim verdicts

Simple and intuitive UI

Deployed and accessible via URL

-- Disclaimer:

This tool assists in fact-checking by leveraging live web data and large language models.
It does not guarantee absolute accuracy and should be used as a decision-support system, not a sole authority.