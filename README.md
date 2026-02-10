# QA_rag

A small QA / retrieval-augmented generation (RAG) sample that demonstrates querying local context or documents and answering questions using an LLM.

## Overview

This repository contains a minimal example (`main.py`) that accepts a user question, fetches or prepares contextual information, and uses a configured LLM to produce an answer. The project focuses on the RAG pattern and example orchestration, not on production deployment.

## Project structure

- `.env` Optional local environment variables (API keys, endpoints)
- `main.py` Example runner / CLI for asking questions
- `.idea/` PyCharm metadata (ignore)

## Prerequisites

- Python 3.8+
- An LLM provider (e.g., Azure OpenAI) configured via environment variables or your own adapter.

## Quickstart

1. Add your credentials to `.env` or set them in your environment.
2. Run:

```bash
python main.py
```

## Usage

- `main.py` will prompt for a question and optionally load local context or documents before calling the LLM.
- Check the top of `main.py` for configurable flags or environment variable names.

## Notes

- This is an example project — extend the fetcher, vector store, or prompt templates to match your use case.
- Ignore `.idea/` in version control.

If you want, I can add a short example input/output, a sample `.env` template, or a `requirements.txt` next.

## Why Azure OpenAI?

- Familiar enterprise integration: Azure offers a managed hosting option for OpenAI models that fits enterprise security and compliance needs.
- Centralized key and network management: Azure lets teams control access, logging, and private network routing at the subscription level.
- Model deployments: Azure separates model deployment names from API keys, making it easy to switch or stage model deployments without changing code.

This project uses a generic LLM adapter pattern so you can swap providers, but the README and `.env` examples assume Azure-style environment names for convenience.

## .env variables (expected)

Add these to a local `.env` file or set them in your environment. Variable names match common Azure/OpenAI integration patterns used in sample projects here.

- `AZURE_OPENAI_ENDPOINT` — The base endpoint for your Azure OpenAI resource (for example: `https://my-resource.openai.azure.com`).
- `AZURE_OPENAI_KEY` — The API key for the Azure OpenAI resource.
- `AZURE_OPENAI_DEPLOYMENT` — The deployment name (model) you've created in Azure (for example: `gpt-4-deploy`).
- `AZURE_OPENAI_API_VERSION` — Optional: API version used by the SDK or adapter (example: `2023-05-15`); your code may default this if unset.

Security notes:

- Never commit `.env` to source control. Add `.env` to `.gitignore` when storing secrets locally.
- For production, prefer a secret store (KeyVault, environment-specific secret manager) and avoid file-based secrets.

## Where the `.env` values are used

- `main.py` reads these variables (or the adapter module it calls does) to build requests to the LLM provider. Check the top of `main.py` for exact environment variable names and the adapter invocation.

If you'd like, I can add a small `.env.example` file and a short example of `main.py` output next.
