# AI Multimodal RAG Assistant

An AI-powered full-stack application that allows users to chat with PDFs, audio files, and video files using semantic search and Large Language Models (LLMs). The system supports timestamp-aware playback, automatic transcription, summarization, vector-based retrieval, and persistent chat history.

---

# Features

* Upload and chat with PDF documents
* Upload and chat with audio files
* Upload and chat with video files
* Whisper-based audio/video transcription
* OpenAI-powered chatbot responses
* Semantic vector search using FAISS
* Timestamp-aware retrieval for audio/video
* Clickable timestamp playback navigation
* Automatic content summarization
* MongoDB chat history storage
* Dockerized backend and frontend
* CI/CD pipeline using GitHub Actions

---

# Tech Stack

## Frontend

* React
* Axios
* CSS

## Backend

* FastAPI
* OpenAI API
* Whisper
* FAISS
* Sentence Transformers
* MongoDB Atlas

## DevOps

* Docker
* Docker Compose
* GitHub Actions

---

# System Architecture

```text
Upload File
     ↓
Extract Text / Transcription
     ↓
Chunking
     ↓
Embedding Generation
     ↓
FAISS Vector Storage
     ↓
Semantic Search
     ↓
OpenAI Response Generation
     ↓
Timestamp-Based Playback
```

---

# Supported File Types

* PDF
* MP3
* WAV
* MP4
* MOV

---

# Project Structure

```text
project-root/
│
├── backend/
│   ├── app/
│   │   ├── routes/
│   │   ├── services/
│   │   ├── database.py
│   │   └── main.py
│   │
│   ├── Dockerfile
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   ├── public/
│   └── Dockerfile
│
├── docker-compose.yml
└── README.md
```

---

# Installation

## Backend Setup

```bash
cd backend

pip install -r requirements.txt

uvicorn app.main:app --reload
```

---

## Frontend Setup

```bash
cd frontend

npm install

npm run dev
```

---

# Environment Variables

Create a `.env` file inside `backend/`

```env
OPENAI_API_KEY=your_openai_api_key
```

---

# MongoDB Setup

1. Create MongoDB Atlas cluster
2. Add database user
3. Add IP access rule
4. Copy connection string
5. Add MongoDB URL inside:

```text
backend/app/database.py
```

---

# Docker Setup

## Build Backend

```bash
cd backend

docker build -t ai-chatbot .
```

## Run Backend

```bash
docker run -p 8000:8000 ai-chatbot
```

---

# Docker Compose

```bash
docker-compose up
```

---

# API Endpoints

## Upload File

```text
POST /upload
```

## Chat

```text
POST /chat
```

## Chat History

```text
GET /history
```

## Summary

```text
GET /summary
```

---

# Key Functionalities

## Timestamp Navigation

Users can click timestamps returned by the chatbot to jump directly to the relevant part of the audio/video.

---

## Semantic Search

The system converts document chunks into embeddings and stores them in a FAISS vector index for efficient semantic retrieval.

---

## Automatic Summarization

Uploaded content is automatically summarized using OpenAI LLMs.

---

# CI/CD Pipeline

GitHub Actions workflow automatically runs on push to repository.

Workflow file:

```text
.github/workflows/ci.yml
```

---

# Future Improvements

* JWT Authentication
* Streaming chatbot responses
* Redis caching
* Cloud deployment
* Multi-user support
* PostgreSQL integration
* Kubernetes deployment

---

# Screenshots

Add screenshots here:

* Upload page
* Chat interface
* Timestamp playback
* Summary section
* MongoDB collection
* Swagger API docs

---

# Demo

Add demo video link here.

---

# Author

Developed as a Full Stack AI Interview Assessment Project.
