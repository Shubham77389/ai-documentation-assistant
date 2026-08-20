# AI Document Assistant

An AI-powered document assistant that allows users to upload PDF documents or import documentation from URLs and ask questions about their content.

The application uses Retrieval-Augmented Generation (RAG) to retrieve relevant document content before generating an AI-powered answer.

---

# Features

- 📄 Upload and process PDF documents
- 🌐 Import documentation from URLs
- 🧠 Retrieval-Augmented Generation (RAG)
- 🔎 Semantic similarity search using embeddings
- 🤖 AI-generated answers using OpenAI
- 📚 Multiple document sources
- 🔗 Source attribution for generated answers
- 🗑️ Clear loaded documents
- 🎨 Professional responsive UI with interactive hover effects
- 🐳 Fully Dockerized
- ⚡ FastAPI backend

---

# Architecture

```text
                    ┌──────────────────┐
                    │      User        │
                    └────────┬─────────┘
                             │
                             ▼
                  ┌─────────────────────┐
                  │    Web Frontend     │
                  │ HTML / CSS / JS     │
                  └──────────┬──────────┘
                             │
                             ▼
                  ┌─────────────────────┐
                  │      FastAPI        │
                  │      Backend        │
                  └──────────┬──────────┘
                             │
              ┌──────────────┴──────────────┐
              │                             │
              ▼                             ▼
       ┌─────────────┐               ┌─────────────┐
       │  PDF Loader │               │ URL Loader  │
       └──────┬──────┘               └──────┬──────┘
              │                             │
              └──────────────┬──────────────┘
                             ▼
                    ┌─────────────────┐
                    │ Text Chunking   │
                    └────────┬────────┘
                             ▼
                    ┌─────────────────┐
                    │   Embeddings    │
                    │ Sentence        │
                    │ Transformers    │
                    └────────┬────────┘
                             ▼
                    ┌─────────────────┐
                    │ Similarity      │
                    │ Search          │
                    └────────┬────────┘
                             ▼
                    ┌─────────────────┐
                    │ Relevant        │
                    │ Context         │
                    └────────┬────────┘
                             ▼
                    ┌─────────────────┐
                    │    OpenAI       │
                    │  Answer Model   │
                    └────────┬────────┘
                             ▼
                    ┌─────────────────┐
                    │ Answer + Source │
                    └─────────────────┘