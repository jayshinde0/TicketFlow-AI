# ConfiTicketAI — User Manual

**Project Title:** ConfiTicketAI: Intelligent Auto-Handling of Support Tickets with Confidence-Based Human-in-the-Loop (HITL)
**Document Type:** End-User Manual — Final Year B.Tech Project Black Book
**Version:** 1.0
**Application Name:** TicketFlow AI
**GitHub Repository:** https://github.com/jayshinde0/TicketFlow-AI
**Technology Stack:** React 18 · FastAPI · MongoDB · ChromaDB · Ollama (Mistral-Nemo) · Sentence Transformers

---

## Table of Contents

### PART A — PROJECT SETUP

- [S1. Prerequisites — What You Need to Install](#s1-prerequisites--what-you-need-to-install)
- [S2. Step-by-Step Installation Guide](#s2-step-by-step-installation-guide)
  - [S2.1 Clone the Repository](#s21-clone-the-repository)
  - [S2.2 Backend Setup (Python / FastAPI)](#s22-backend-setup-python--fastapi)
  - [S2.3 Frontend Setup (React)](#s23-frontend-setup-react)
  - [S2.4 MongoDB Setup](#s24-mongodb-setup)
  - [S2.5 ChromaDB Setup](#s25-chromadb-setup)
  - [S2.6 Ollama LLM Setup (Mistral-Nemo)](#s26-ollama-llm-setup-mistral-nemo)
  - [S2.7 Environment Configuration (.env)](#s27-environment-configuration-env)
  - [S2.8 Train the ML Models](#s28-train-the-ml-models)
  - [S2.9 Seed the Database](#s29-seed-the-database)
  - [S2.10 Start All Services](#s210-start-all-services)
- [S3. Verify the Installation](#s3-verify-the-installation)
- [S4. Quick Health Check Script](#s4-quick-health-check-script)
- [S5. Troubleshooting Setup Issues](#s5-troubleshooting-setup-issues)
- [S6. All Default Credentials](#s6-all-default-credentials)

### PART B — USER GUIDE

1. [Introduction](#1-introduction)
2. [System Requirements](#2-system-requirements)
3. [Accessing the Application](#3-accessing-the-application)
4. [User Roles and Permissions](#4-user-roles-and-permissions)
5. [Getting Started — Registration and Login](#5-getting-started--registration-and-login)
6. [Landing Page and Public Features](#6-landing-page-and-public-features)
7. [Dashboard (All Roles)](#7-dashboard-all-roles)
8. [Submit Ticket (End User)](#8-submit-ticket-end-user)
9. [My Tickets (End User)](#9-my-tickets-end-user)
10. [Ticket Detail Page](#10-ticket-detail-page)
11. [Ticket Journey Dashboard](#11-ticket-journey-dashboard)
12. [Agent Queue (Agent / Admin)](#12-agent-queue-agent--admin)
13. [Analytics Page (Agent / Admin)](#13-analytics-page-agent--admin)
14. [Knowledge Base (Agent / Admin)](#14-knowledge-base-agent--admin)
15. [Admin Panel](#15-admin-panel)
16. [Admin Queue](#16-admin-queue)
17. [Security Feed (Admin / Agent)](#17-security-feed-admin--agent)
18. [Simulation Mode (Admin)](#18-simulation-mode-admin)
19. [Model Evaluation Page (Public)](#19-model-evaluation-page-public)
20. [Understanding AI Analysis Results](#20-understanding-ai-analysis-results)
21. [Notifications and Real-Time Updates](#21-notifications-and-real-time-updates)
22. [Common Error Messages and Solutions](#22-common-error-messages-and-solutions)
23. [Frequently Asked Questions](#23-frequently-asked-questions)
24. [Glossary](#24-glossary)

---

---

# PART A — PROJECT SETUP

> This part is for developers, evaluators, and project reviewers who need to install and run ConfiTicketAI locally from the GitHub repository.

---

## S1. Prerequisites — What You Need to Install

Before cloning the project, install the following software on your computer. Each item includes the download link and the exact version required.

### S1.1 Software Prerequisites Table

| # | Software | Required Version | Download Link | Purpose |
|---|---|---|---|---|
| 1 | **Git** | Any recent version | https://git-scm.com/downloads | Clone the repository |
| 2 | **Python** | 3.11 or higher | https://www.python.org/downloads/ | Backend (FastAPI, ML models) |
| 3 | **Node.js + npm** | Node 18+ / npm 9+ | https://nodejs.org/en/download | Frontend (React application) |
| 4 | **MongoDB** | 7.0+ (Community Edition) | https://www.mongodb.com/try/download/community | Primary database |
| 5 | **Ollama** | Latest | https://ollama.com/download | Local LLM inference server |
| 6 | **Visual Studio Code** | Any | https://code.visualstudio.com/ | Recommended code editor |

> **Minimum Hardware:** 8 GB RAM, 4-core CPU, 15 GB free disk space.
> **Recommended:** 16 GB RAM, 8-core CPU (Ollama + Mistral-Nemo needs at least 8 GB RAM alone).

### S1.2 Checking If You Already Have These

Open a terminal (PowerShell on Windows, Terminal on Mac/Linux) and run the following commands to check what is already installed:

```bash
git --version
# Expected: git version 2.x.x

python --version
# Expected: Python 3.11.x or 3.12.x

node --version
# Expected: v18.x.x or higher

npm --version
# Expected: 9.x.x or higher

mongod --version
# Expected: db version v7.x.x

ollama --version
# Expected: ollama version 0.x.x
```

If any command returns "not found" or "not recognized", install that software first before proceeding.

---

## S2. Step-by-Step Installation Guide

### S2.1 Clone the Repository

Open a terminal and run:

```bash
git clone https://github.com/jayshinde0/TicketFlow-AI.git
cd TicketFlow-AI
```

This creates a folder called `TicketFlow-AI` with all project files.

**Verify the structure looks like this:**
```
TicketFlow-AI/
├── backend/           ← Python/FastAPI server
├── frontend/          ← React application
├── SETUP_GUIDE.md
├── SYSTEM_ARCHITECTURE.md
├── check_services.ps1 ← Windows health check script
├── check_services.sh  ← Linux/Mac health check script
└── README.md
```

---

### S2.2 Backend Setup (Python / FastAPI)

This sets up the Python environment and installs all backend libraries.

#### Step 1 — Navigate to the backend folder

```bash
cd backend
```

#### Step 2 — Create a Python virtual environment

A virtual environment keeps all project libraries isolated from your system Python.

**Windows (PowerShell):**
```powershell
python -m venv venv
```

**Mac / Linux:**
```bash
python3 -m venv venv
```

#### Step 3 — Activate the virtual environment

**Windows (PowerShell):**
```powershell
venv\Scripts\activate
```

After running this, your terminal prompt changes to show `(venv)` at the start, confirming the environment is active.

**Mac / Linux:**
```bash
source venv/bin/activate
```

> **Important:** You must activate the virtual environment every time you open a new terminal to work on the backend.

#### Step 4 — Install PyTorch (CPU-only build — required first)

PyTorch must be installed with the CPU-only wheel before the rest of the requirements. This avoids downloading the large 2 GB CUDA version unnecessarily.

```bash
pip install torch==2.3.0+cpu --index-url https://download.pytorch.org/whl/cpu
```

This takes 3–5 minutes depending on internet speed. The download is approximately 180 MB.

#### Step 5 — Install all other Python dependencies

```bash
pip install -r requirements.txt
```

This installs all 30+ libraries listed in `requirements.txt`. Key packages installed:

| Package | Version | Purpose |
|---|---|---|
| fastapi | 0.115.0 | Web API framework |
| uvicorn | 0.30.0 | ASGI server to run FastAPI |
| motor | 3.4.0 | Async MongoDB driver |
| pymongo | 4.7.2 | MongoDB Python client |
| scikit-learn | 1.5.0 | ML models (Logistic Regression, Random Forest) |
| sentence-transformers | 3.0.0 | Text embedding model (all-MiniLM-L6-v2) |
| chromadb | 0.5.23 | Vector database client |
| spacy | 3.8.4 | NLP preprocessing (tokenization, lemmatization) |
| transformers | 4.41.0 | HuggingFace models (sentiment analysis) |
| lime | 0.2.0.1 | LIME explainability |
| apscheduler | 3.10.4 | Background job scheduler |
| python-jose | 3.3.0 | JWT authentication |
| bcrypt | 4.1.3 | Password hashing |
| loguru | 0.7.2 | Logging |
| pandas | 2.2.2 | Data processing for ML training |
| numpy | 1.26.4 | Numerical computing |

> **Note:** The full installation may take 5–10 minutes. Some packages like `sentence-transformers` and `transformers` are large. Ensure you have a stable internet connection.

#### Step 6 — Download the spaCy language model

spaCy requires a separate download for its English language model:

```bash
python -m spacy download en_core_web_sm
```

Expected output:
```
✔ Download and installation successful
You can now load the package via spacy.load('en_core_web_sm')
```

---

### S2.3 Frontend Setup (React)

Open a **new terminal** (keep the backend terminal open). Navigate to the frontend folder:

```bash
cd frontend
```

#### Install all Node.js dependencies

```bash
npm install
```

This reads `package.json` and installs all required packages into the `node_modules` folder. Key packages installed:

| Package | Version | Purpose |
|---|---|---|
| react | 18.3.0 | Frontend UI framework |
| react-router-dom | 6.23.0 | Page routing |
| axios | 1.7.0 | HTTP requests to backend API |
| recharts | 2.12.0 | Charts and graphs |
| socket.io-client | 4.7.5 | WebSocket real-time updates |
| framer-motion | 12.38.0 | Animations |
| lucide-react | 0.390.0 | Icons |
| react-hot-toast | 2.4.1 | Toast notifications |
| tailwindcss | (via react-scripts) | CSS styling |

> **Note:** `npm install` may take 2–4 minutes and will create a `node_modules` folder (~200 MB). This is normal.

#### Create the frontend environment file (optional but recommended)

```bash
# Windows PowerShell:
echo "REACT_APP_API_URL=http://localhost:8000" > .env

# Mac / Linux:
echo "REACT_APP_API_URL=http://localhost:8000" > .env
```

---

### S2.4 MongoDB Setup

You have two options: local installation or cloud (Atlas free tier).

#### Option A — MongoDB Atlas (Cloud, Recommended for Beginners)

MongoDB Atlas provides a free cloud database with no local installation required.

1. Go to **https://www.mongodb.com/cloud/atlas**
2. Click **Try Free** and create an account.
3. Create a new **Free Cluster** (M0 tier — always free).
4. Under **Database Access**, create a database user:
   - Username: `ticketflow_user`
   - Password: choose a strong password (save it!)
   - Role: **Read and write to any database**
5. Under **Network Access**, click **Add IP Address → Allow Access from Anywhere** (for development).
6. Under **Clusters**, click **Connect → Connect your application**.
7. Copy the connection string. It looks like:
   ```
   mongodb+srv://ticketflow_user:<password>@cluster0.xxxxx.mongodb.net/?retryWrites=true&w=majority
   ```
8. Replace `<password>` with the password you set in Step 4.
9. Use this string as `MONGODB_URL` in your `.env` file (see Section S2.7).

#### Option B — Local MongoDB Installation

**Windows:**
1. Download MongoDB Community Server from https://www.mongodb.com/try/download/community
2. Run the installer (.msi file). Select **Complete** installation.
3. Check **Install MongoDB as a Service** (runs automatically on startup).
4. Click Install.
5. MongoDB starts automatically. Verify:
   ```powershell
   mongosh
   # Should show MongoDB shell prompt
   ```

**Mac:**
```bash
brew tap mongodb/brew
brew install mongodb-community@7.0
brew services start mongodb-community@7.0
```

**Linux (Ubuntu):**
```bash
sudo apt-get install -y mongodb-org
sudo systemctl start mongod
sudo systemctl enable mongod
```

For local MongoDB, use `MONGODB_URL=mongodb://localhost:27017` in your `.env` file.

---

### S2.5 ChromaDB Setup

ChromaDB is the vector database that stores ticket embeddings for semantic search. It runs as a local server.

#### Install ChromaDB (already included in requirements.txt)

ChromaDB is installed when you ran `pip install -r requirements.txt` in Step S2.2. No separate installation is needed.

#### Run ChromaDB as a local server

Open a **new terminal**, activate the virtual environment, navigate to the backend folder, and run:

```bash
# Navigate to backend folder
cd backend

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Start ChromaDB server
chroma run --host localhost --port 8001 --path ./chroma_data
```

Expected output:
```
Running Chroma at: localhost:8001
Saving data to: ./chroma_data
Connect to chroma at: http://localhost:8001
```

> **Keep this terminal open** while using the application. ChromaDB must stay running.

#### Verify ChromaDB is running

In a separate terminal:
```bash
curl http://localhost:8001/api/v1/heartbeat
# Expected: {"nanosecond heartbeat": 123456789}
```

---

### S2.6 Ollama LLM Setup (Mistral-Nemo)

Ollama runs the Mistral-Nemo large language model locally on your machine. This is used for generating AI responses to tickets.

#### Step 1 — Install Ollama

**Windows:**
1. Download the installer from **https://ollama.com/download**
2. Run `OllamaSetup.exe`.
3. Follow the installation wizard (click Next → Install → Finish).
4. Ollama installs as a background service and starts automatically.

**Mac:**
1. Download from **https://ollama.com/download**
2. Open the `.dmg` file and drag Ollama to Applications.
3. Open Ollama from Applications — it appears as a menu bar icon.

**Linux:**
```bash
curl -fsSL https://ollama.com/install.sh | sh
```

#### Step 2 — Pull the Mistral-Nemo model

```bash
ollama pull mistral-nemo
```

> **This downloads approximately 7 GB.** Ensure you have sufficient disk space and a stable internet connection. The download may take 10–30 minutes depending on your connection speed.

Expected output during download:
```
pulling manifest
pulling ff82381e2bea... 100% ▕████████████████▏ 7.1 GB
pulling 43070e2d4e53... 100% ▕████████████████▏ 11 KB
verifying sha256 digest
writing manifest
success
```

#### Step 3 — Start the Ollama server

```bash
ollama serve
```

Expected output:
```
time=2026-xx-xx level=INFO source=server.go msg="Listening on 127.0.0.1:11434"
```

#### Step 4 — Verify Ollama is working

```bash
curl http://localhost:11434/api/tags
```

Expected output (should include mistral-nemo in the list):
```json
{"models":[{"name":"mistral-nemo:latest","model":"mistral-nemo:latest",...}]}
```

> **Alternative LLM:** If your machine does not have enough RAM for Mistral-Nemo (needs ~8 GB), the system also supports **Cerebras** (cloud) and **Qwen** (cloud). See Section S2.7 for how to configure an alternative provider.

---

### S2.7 Environment Configuration (.env)

The backend reads all configuration from a `.env` file. This file is not included in the repository (for security). You must create it from the provided template.

#### Step 1 — Copy the example file

```bash
# Navigate to backend folder
cd backend

# Windows PowerShell:
copy .env.example .env

# Mac / Linux:
cp .env.example .env
```

#### Step 2 — Open and edit the .env file

Open `backend/.env` in any text editor (Notepad, VS Code, etc.) and fill in the values:

```env
# ─── Application ──────────────────────────────────────────────────────
APP_NAME=TicketFlow AI
DEBUG=false
CORS_ORIGINS=["http://localhost:3000","http://localhost:5173"]

# ─── Security ─────────────────────────────────────────────────────────
# Change this to any random string of 32+ characters
SECRET_KEY=my-super-secret-key-change-this-before-deployment-2024
ACCESS_TOKEN_EXPIRE_MINUTES=1440

# ─── MongoDB ──────────────────────────────────────────────────────────
# Use ONE of the following:
# Option A (Local MongoDB):
MONGODB_URL=mongodb://localhost:27017
# Option B (MongoDB Atlas — replace with your connection string):
# MONGODB_URL=mongodb+srv://ticketflow_user:yourpassword@cluster0.xxxxx.mongodb.net/?retryWrites=true&w=majority

DATABASE_NAME=ticketflow_ai

# ─── Upstash Redis (Optional — for distributed caching) ───────────────
# Leave empty to disable caching (system still works without it)
UPSTASH_REDIS_REST_URL=
UPSTASH_REDIS_REST_TOKEN=

# ─── ChromaDB ─────────────────────────────────────────────────────────
CHROMA_HOST=localhost
CHROMA_PORT=8001

# ─── LLM Provider ─────────────────────────────────────────────────────
# "auto"     = use cerebras if key is set, else ollama
# "ollama"   = local Ollama (default for local dev)
# "cerebras" = Cerebras cloud (fast, needs API key)
# "qwen"     = Qwen / DashScope (needs API key)
LLM_PROVIDER=ollama

# ─── Ollama (default local LLM) ───────────────────────────────────────
OLLAMA_URL=http://localhost:11434
OLLAMA_MODEL=mistral-nemo

# ─── Cerebras (optional cloud alternative if no GPU) ──────────────────
CEREBRAS_API_KEY=
CEREBRAS_MODEL=llama-3.3-70b

# ─── ML Settings ──────────────────────────────────────────────────────
EMBEDDING_MODEL=all-MiniLM-L6-v2
SENTIMENT_MODEL=cardiffnlp/twitter-roberta-base-sentiment

# ─── Confidence Thresholds ────────────────────────────────────────────
CONFIDENCE_HIGH_THRESHOLD=0.85
CONFIDENCE_LOW_THRESHOLD=0.60
SLA_BREACH_THRESHOLD=0.75
HALLUCINATION_SIM_THRESHOLD=0.3
DUPLICATE_EXACT_THRESHOLD=0.95
DUPLICATE_POSSIBLE_THRESHOLD=0.85
FEEDBACK_RETRAIN_THRESHOLD=50
SENTIMENT_NEGATIVE_THRESHOLD=0.85
```

#### Key fields to fill in

| Field | What to put | Example |
|---|---|---|
| `SECRET_KEY` | Any random string, 32+ characters | `ticketflow-secret-2024-xk29mq` |
| `MONGODB_URL` | Your MongoDB connection string | `mongodb://localhost:27017` |
| `OLLAMA_URL` | Ollama server URL (default) | `http://localhost:11434` |
| `OLLAMA_MODEL` | Model name you pulled | `mistral-nemo` |
| `LLM_PROVIDER` | Which LLM to use | `ollama` |

> **Never commit your `.env` file to GitHub.** It is already listed in `.gitignore` to prevent this.

---

### S2.8 Train the ML Models

The machine learning models (category classifier, priority classifier, SLA predictor) must be trained before the system can classify tickets.

Navigate to the `backend` folder with the virtual environment active:

```bash
cd backend

# Activate virtual environment if not already active
# Windows: venv\Scripts\activate
# Mac/Linux: source venv/bin/activate

# Run the training script
python -m ml.train
```

**What this does:**
1. Generates 5,000–10,000 synthetic IT support ticket training samples
2. Performs a 70/15/15 train/validation/test split
3. Extracts TF-IDF + metadata features (1,500–8,000 dimensions)
4. Trains the **Category Classifier** (Logistic Regression) with 5-fold GridSearchCV
5. Trains the **Priority Classifier** (Random Forest)
6. Trains the **SLA Breach Predictor** (Random Forest)
7. Saves all model artifacts to `backend/ml/artifacts/`

**Expected output:**
```
═══ TicketFlow AI Training Run: 20260321_075028 ═══
Step 1/6 → Loading training data...
  Generated 5000 synthetic training samples
Step 2/6 → Stratified 70/15/15 split...
  Split sizes → train: 3499, val: 750, test: 751
Step 3/6 → Preprocessing text...
Step 4/6 → Building TF-IDF feature matrix...
  Vocab size: 1597
Step 5/6 → Training Category Classifier (LR + GridSearchCV)...
  Best C: 1.0 | CV F1-macro: 1.0000
  Category Classifier → Test F1 (macro): 1.0000
Step 6/6 → Training SLA Breach Predictor...
  SLA Predictor → Test AUC-ROC: 0.7963
══════════════════════════════════════════════════
Training Complete
```

**Files created in `backend/ml/artifacts/`:**

| File | Description |
|---|---|
| `category_model.pkl` | Trained Logistic Regression classifier |
| `priority_model.pkl` | Trained Random Forest classifier |
| `sla_model.pkl` | Trained SLA breach predictor |
| `tfidf_vectorizer.pkl` | Fitted TF-IDF feature extractor |
| `training_metrics_TIMESTAMP.json` | Training results and per-category metrics |

> **Training time:** Approximately 25–35 seconds on a standard laptop.

---

### S2.9 Seed the Database

After training the models, populate MongoDB with default users, sample agents, and knowledge base articles.

#### Seed default users (admin, agent, end user)

```bash
cd backend
python seed_users.py
```

This creates three test accounts:

| Name | Email | Password | Role |
|---|---|---|---|
| Test User | user@test.com | test1234 | user |
| Test Agent | agent@test.com | test1234 | agent |
| Test Admin | admin@test.com | test1234 | admin |

Expected output:
```
Seeding test users into MongoDB Atlas...

  ✅ Created: user@test.com  (role=user)
  ✅ Created: agent@test.com  (role=agent)
  ✅ Created: admin@test.com  (role=admin)

Done — 3 created, 0 skipped.
```

#### Seed sample support agents (12 department agents)

```bash
python seed_agents.py
```

This creates 12 specialist agents across 6 departments (Network, Software, Database, Security, Billing, HR/Facilities). All agents use password `Agent@123`.

Expected output:
```
🔧 Seeding support agents...
  ✓ Created: John Network (NETWORK)
  ✓ Created: Sarah Network (NETWORK)
  ✓ Created: Mike Software (SOFTWARE)
  ... (12 agents total)

✅ Seeding complete! Created: 12 agents
Default password for all agents: Agent@123
```

#### Seed the Knowledge Base (optional but recommended)

```bash
python seed_knowledge_base.py
```

This creates 10 sample knowledge base articles (one per category: Auth, Network, Software, Hardware, Access, Billing, Email, etc.) and loads them into both MongoDB and ChromaDB for RAG retrieval.

Expected output:
```
🌱 Seeding Knowledge Base...
  ✅ Created: KB-AUTH001 - Password Reset Email Not Received
  ✅ Created: KB-NET001  - VPN Connection Timeout Error 800
  ✅ Created: KB-SOFT001 - Microsoft Teams Installation
  ✅ Created: KB-HARD001 - Office Printer Not Responding
  ✅ Created: KB-EMAIL001 - Outlook Not Syncing New Emails
  ✅ Created: KB-ACCESS001 - Shared Drive Access Request
  ✅ Created: KB-PERF001 - Computer Running Slow
  ✅ Created: KB-WIFI001 - WiFi Keeps Disconnecting
  ✅ Created: KB-EXCEL001 - Excel Crashing When Opening Large Files
  ✅ Created: KB-LOGIN001 - Account Locked After Multiple Failed Login Attempts

✨ Successfully created 10 knowledge base articles!
```

---

### S2.10 Start All Services

You need **four separate terminals** running simultaneously. Start them in this order:

#### Terminal 1 — Ollama (LLM server)

```bash
ollama serve
```

Leave this terminal open. Ollama must be running for LLM response generation.

#### Terminal 2 — ChromaDB (Vector database)

```bash
cd backend
# Activate venv first:
# Windows: venv\Scripts\activate
# Mac/Linux: source venv/bin/activate

chroma run --host localhost --port 8001 --path ./chroma_data
```

Leave this terminal open.

#### Terminal 3 — FastAPI Backend

```bash
cd backend
# Activate venv if not already:
# Windows: venv\Scripts\activate
# Mac/Linux: source venv/bin/activate

python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Expected output on success:
```
═══ TicketFlow AI Backend Starting ═══
MongoDB connected and indexes created.
🤖 LLM provider: Ollama (local)
📦 Ollama model: mistral-nemo
APScheduler started: root_cause(5min), sla_check(2min), escalation(5min)
TicketFlow AI is ready!
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
```

#### Terminal 4 — React Frontend

```bash
cd frontend
npm start
```

Expected output:
```
Compiled successfully!

You can now view ticketflow-ai-frontend in the browser.

  Local:            http://localhost:3000
  On Your Network:  http://192.168.x.x:3000
```

The browser should automatically open `http://localhost:3000`. If it does not, open it manually.

---

## S3. Verify the Installation

After starting all four services, run these checks:

### Check 1 — Backend health endpoint

Open a browser or run in terminal:
```bash
curl http://localhost:8000/health
```
Expected: `{"status":"ok","service":"TicketFlow AI"}`

### Check 2 — Ollama health

```bash
curl http://localhost:11434/api/tags
```
Expected: JSON response listing `mistral-nemo` in the models array.

### Check 3 — ChromaDB health

```bash
curl http://localhost:8001/api/v1/heartbeat
```
Expected: `{"nanosecond heartbeat": <number>}`

### Check 4 — Backend API documentation

Open in browser: **http://localhost:8000/docs**

The interactive Swagger UI should load showing all 60+ API endpoints.

### Check 5 — Frontend loads

Open in browser: **http://localhost:3000**

The TicketFlow AI landing page should load with the animated hero section.

### Check 6 — Login works

1. Go to `http://localhost:3000/login`
2. Click the **User** demo button to auto-fill credentials.
3. Click **Sign In**.
4. You should be redirected to the Dashboard.

### Check 7 — Submit a test ticket

1. After logging in, click **Submit Ticket** in the sidebar.
2. Enter Subject: `VPN not connecting`
3. Enter Description: `My VPN client is not connecting. I get a timeout error after 30 seconds. I need to access company resources remotely.`
4. Click **Submit Ticket**.
5. After 2–4 seconds, the AI analysis result should appear showing category, priority, confidence score, and an AI-generated response.

---

## S4. Quick Health Check Script

The repository includes a one-command health checker. Run it to see the status of all services at once.

**Windows (PowerShell):**
```powershell
.\check_services.ps1
```

**Mac / Linux:**
```bash
chmod +x check_services.sh
./check_services.sh
```

**Sample output:**
```
🔍 Checking TicketFlow AI Services...

1️⃣  Backend (FastAPI)
   ✅ Backend is running on port 8000

2️⃣  MongoDB
   ✅ MongoDB is running on port 27017

3️⃣  ChromaDB
   ✅ ChromaDB is running on port 8001

4️⃣  Frontend (React)
   ✅ Frontend is running on port 3000

5️⃣  Ollama (Optional - for LLM responses)
   ✅ Ollama is running on port 11434
   Models installed: 1

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Summary: Required services running: 4 / 4

🎉 All required services are running!
   → Open http://localhost:3000 in your browser
   → API Docs: http://localhost:8000/docs
```

---

## S5. Troubleshooting Setup Issues

### Problem: `pip install -r requirements.txt` fails

**Cause:** Missing system dependencies or incompatible Python version.

**Solution:**
```bash
# Check Python version (must be 3.11+)
python --version

# Upgrade pip first
pip install --upgrade pip

# If torch fails, install it separately first
pip install torch==2.3.0+cpu --index-url https://download.pytorch.org/whl/cpu
# Then install the rest
pip install -r requirements.txt
```

---

### Problem: `python -m spacy download en_core_web_sm` fails

**Solution:**
```bash
pip install --upgrade spacy
python -m spacy download en_core_web_sm
```

If your network blocks the download:
```bash
# Download directly
pip install https://github.com/explosion/spacy-models/releases/download/en_core_web_sm-3.8.0/en_core_web_sm-3.8.0-py3-none-any.whl
```

---

### Problem: `Cannot connect to MongoDB`

**Local MongoDB not running:**
```bash
# Windows — start MongoDB service:
net start MongoDB

# Mac:
brew services start mongodb-community@7.0

# Linux:
sudo systemctl start mongod

# Verify:
mongosh
```

**Atlas connection refused:**
- Check IP whitelist in Atlas → Network Access → allow `0.0.0.0/0`
- Verify the connection string has the correct password
- Check that database user exists in Atlas → Database Access

---

### Problem: `Ollama not reachable` or LLM responses not working

```bash
# Check if Ollama is running
ollama list

# Start Ollama server
ollama serve

# Verify Mistral-Nemo is installed
ollama pull mistral-nemo

# Test manually
curl http://localhost:11434/api/generate -d '{"model":"mistral-nemo","prompt":"Say OK","stream":false}'
```

If the machine does not have enough RAM for Mistral-Nemo, use Cerebras cloud instead:
1. Create a free account at https://cloud.cerebras.ai
2. Get an API key
3. In `backend/.env`, set:
   ```env
   LLM_PROVIDER=cerebras
   CEREBRAS_API_KEY=your-api-key-here
   CEREBRAS_MODEL=llama-3.3-70b
   ```
4. Restart the backend.

---

### Problem: `ML models not found` — `FileNotFoundError: sla_model.pkl`

The models have not been trained yet, or the artifacts folder is empty.

```bash
cd backend
python -m ml.train
```

Verify the files exist after training:
```bash
# Windows:
dir ml\artifacts\

# Mac/Linux:
ls ml/artifacts/
```
Should show: `category_model.pkl`, `priority_model.pkl`, `sla_model.pkl`, `tfidf_vectorizer.pkl`

---

### Problem: ChromaDB `Connection refused` on port 8001

ChromaDB is not running. Open a new terminal and start it:
```bash
cd backend
# Activate venv
venv\Scripts\activate   # Windows
# or: source venv/bin/activate

chroma run --host localhost --port 8001 --path ./chroma_data
```

---

### Problem: `npm start` fails — `Module not found`

```bash
cd frontend

# Delete the existing node_modules and reinstall
# Windows:
rmdir /s /q node_modules
# Mac/Linux:
rm -rf node_modules

npm install
npm start
```

---

### Problem: CORS errors in browser console

The frontend is making requests to the wrong backend URL.

1. Check `frontend/.env`:
   ```
   REACT_APP_API_URL=http://localhost:8000
   ```
2. Check `backend/.env`:
   ```
   CORS_ORIGINS=["http://localhost:3000","http://localhost:5173"]
   ```
3. Restart both frontend and backend.

---

### Problem: Tickets are classified as the wrong category

The models need better training data. Retrain with more samples:
```bash
cd backend
python -m ml.train
```

If the problem persists on specific categories (e.g., Software and ServiceRequest), this is a known limitation with synthetic data. These two categories have more overlap and achieve F1 ≈ 0.54–0.78 compared to 1.00 for the others.

---

### Problem: Backend shows `WARNING: Some targets not yet met — SLA AUC >= 0.80`

This is expected. The SLA predictor achieves AUC ≈ 0.73–0.80 on synthetic data. The warning does not stop the system from working. The SLA predictor is functional; it just has not reached the target threshold set for real-world deployment.

---

## S6. All Default Credentials

After seeding, the following accounts are available:

### Primary Test Accounts (seed_users.py)

| Role | Email | Password |
|---|---|---|
| End User | user@test.com | test1234 |
| Agent | agent@test.com | test1234 |
| Admin | admin@test.com | test1234 |

### Login Page Demo Accounts (pre-configured in UI)

| Button Label | Email | Password | Role |
|---|---|---|---|
| User | user@ticketflow.ai | user123 | End User |
| Agent | agent1@ticketflow.ai | agent123 | Agent |
| Admin | admin@ticketflow.ai | admin123 | Admin |

> These demo accounts only work if the backend is seeded with the specific Atlas MongoDB database used by the developer. For a fresh local setup, use the accounts created by `seed_users.py`.

### Department Agent Accounts (seed_agents.py)

All 12 department agents use password: **`Agent@123`**

| Email | Department | Specialization |
|---|---|---|
| john.network@ticketflow.ai | Network | Network Infrastructure |
| sarah.network@ticketflow.ai | Network | Network Security |
| mike.software@ticketflow.ai | Software | Application Support |
| lisa.software@ticketflow.ai | Software | Software Development |
| david.database@ticketflow.ai | Database | Database Administration |
| emma.database@ticketflow.ai | Database | Database Performance |
| alex.security@ticketflow.ai | Security | Security Analysis |
| rachel.security@ticketflow.ai | Security | Incident Response |
| tom.billing@ticketflow.ai | Billing | Billing Support |
| nina.billing@ticketflow.ai | Billing | Payment Processing |
| chris.hrfacilities@ticketflow.ai | HR/Facilities | HR & Facilities |
| amy.hrfacilities@ticketflow.ai | HR/Facilities | Hardware & Facilities |

---

### Complete Setup Summary

| Step | Command | Time |
|---|---|---|
| Clone repo | `git clone https://github.com/jayshinde0/TicketFlow-AI.git` | 1 min |
| Create venv | `python -m venv venv` | 10 sec |
| Activate venv | `venv\Scripts\activate` | Instant |
| Install PyTorch (CPU) | `pip install torch==2.3.0+cpu --index-url ...` | 5 min |
| Install dependencies | `pip install -r requirements.txt` | 5–10 min |
| Download spaCy model | `python -m spacy download en_core_web_sm` | 1 min |
| Install frontend | `npm install` (in frontend folder) | 2–4 min |
| Copy .env | `copy .env.example .env` | Instant |
| Edit .env | Set MONGODB_URL, SECRET_KEY | 5 min |
| Pull Mistral-Nemo | `ollama pull mistral-nemo` | 10–30 min |
| Train ML models | `python -m ml.train` | 1 min |
| Seed users | `python seed_users.py` | 10 sec |
| Seed agents | `python seed_agents.py` | 10 sec |
| Seed knowledge base | `python seed_knowledge_base.py` | 30 sec |
| Start Ollama | `ollama serve` | Instant |
| Start ChromaDB | `chroma run --host localhost --port 8001 --path ./chroma_data` | Instant |
| Start backend | `python -m uvicorn main:app --reload --port 8000` | 10 sec |
| Start frontend | `npm start` | 30 sec |
| **Total** | | **~30–50 min** |

---

# PART B — USER GUIDE

## 1. Introduction

### 1.1 About ConfiTicketAI

ConfiTicketAI (deployed as **TicketFlow AI**) is an intelligent IT support ticket management system that uses artificial intelligence to automatically classify, prioritise, and respond to support tickets. The system replaces manual triage by a 10-agent AI pipeline that processes each ticket in seconds and decides how it should be handled.

The key innovation is **Confidence-Based Human-in-the-Loop (HITL) routing**: instead of either automating everything blindly or passing every ticket to a human, the system measures its own confidence and routes tickets accordingly.

| Routing Decision | What It Means |
|---|---|
| **AUTO_RESOLVE** | AI is highly confident. Ticket resolved automatically with a generated response. |
| **SUGGEST_TO_AGENT** | AI is fairly confident. Suggested response is shown to an agent for quick approval. |
| **ESCALATE_TO_AGENT** | AI is uncertain. Ticket handed to an agent for manual handling. |
| **ESCALATE_TO_HUMAN** | AI cannot handle it safely (security threat, very low confidence, or high SLA risk). Full human specialist review required. |

### 1.2 Key Features

- **10-Agent AI Pipeline** — NLP preprocessing, sentiment analysis, category and priority classification, RAG-based response generation, confidence scoring, HITL routing, duplicate detection, LIME explainability, and audit logging all run automatically on every ticket.
- **Confidence Scoring** — A weighted formula combining ML model probability (40%), vector similarity (15%), keyword match (20%), text quality (10%), and user tier (10%) produces a score between 10% and 95%.
- **RAG Response Generation** — Mistral-Nemo 7B LLM generates responses grounded in past resolved tickets and knowledge base articles retrieved from ChromaDB.
- **SLA Breach Prediction** — A Random Forest model predicts the probability of SLA breach before it occurs.
- **Security Threat Detection** — Three-stage pipeline (keyword scan, pattern matching, LLM deep analysis) detects phishing, malware, data breaches, and social engineering attacks.
- **Real-Time Updates** — WebSocket connection pushes new ticket alerts, SLA warnings, and security notifications to the dashboard without page refresh.
- **LIME Explainability** — Every AI classification decision includes a word-level explanation showing which keywords drove the prediction.
- **Duplicate Detection** — Semantic similarity search prevents duplicate tickets from flooding the queue.

### 1.3 Who This Manual Is For

This manual covers three types of users:
- **End Users (customers/employees)** who submit tickets and track their status.
- **Agents (support staff / senior engineers)** who review AI suggestions and handle escalated tickets.
- **Administrators** who manage the system, monitor security, and control the AI models.

---

## 2. System Requirements

### 2.1 For End Users (Browser-Based Access)

| Requirement | Minimum | Recommended |
|---|---|---|
| Web Browser | Chrome 100+, Firefox 100+, Edge 100+ | Chrome 120+ |
| Internet Connection | 1 Mbps | 5 Mbps |
| Screen Resolution | 1024 × 768 | 1920 × 1080 |
| JavaScript | Must be enabled | — |
| Cookies | Must be enabled (session tokens) | — |

No software installation is required for end users.

### 2.2 For Local Development / Self-Hosted Setup

| Component | Requirement |
|---|---|
| Operating System | Windows 10/11, macOS 12+, Ubuntu 22.04+ |
| Python | 3.11+ |
| Node.js | 18+ |
| MongoDB | 7.0+ (local or MongoDB Atlas) |
| Ollama | Latest version with Mistral-Nemo model pulled |
| RAM | Minimum 8 GB (16 GB recommended for LLM) |
| Disk Space | 10 GB (models + database) |

### 2.3 Network Ports (Local Setup)

| Service | Port |
|---|---|
| React Frontend | 3000 |
| FastAPI Backend | 8000 |
| MongoDB | 27017 |
| ChromaDB | 8001 |
| Ollama LLM | 11434 |

---

## 3. Accessing the Application

### 3.1 Web Access

Open any supported browser and navigate to the application URL provided by your administrator.

If running locally:
```
http://localhost:3000
```

### 3.2 Application URL Structure

| URL Path | Page | Access |
|---|---|---|
| `/` | Landing / Home Page | Public |
| `/model-evaluation` | ML Model Evaluation | Public |
| `/login` | Login Page | Public |
| `/register` | Registration Page | Public |
| `/dashboard` | Main Dashboard | All logged-in users |
| `/submit` | Submit New Ticket | All logged-in users |
| `/my-tickets` | Personal Ticket History | All logged-in users |
| `/tickets/:id` | Ticket Detail View | All logged-in users |
| `/journey` | Ticket Journey Tracker | All logged-in users |
| `/queue` | Agent Review Queue | Agent, Senior Engineer, Admin |
| `/analytics` | Analytics & Performance | Agent, Senior Engineer, Admin |
| `/knowledge` | Knowledge Base | Agent, Senior Engineer, Admin |
| `/admin` | Admin Panel | Admin only |
| `/admin/queue` | Admin Monitoring Queue | Admin, Agent |
| `/admin/security` | Security Threat Feed | Admin, Agent |
| `/admin/simulation` | Simulation Mode | Admin only |

---

## 4. User Roles and Permissions

The system defines four roles. Each role has a specific set of pages and actions available.

### 4.1 Role Comparison Table

| Feature / Page | User | Agent | Senior Engineer | Admin |
|---|:---:|:---:|:---:|:---:|
| Submit Ticket | ✅ | ✅ | ✅ | ✅ |
| View Own Tickets | ✅ | ✅ | ✅ | ✅ |
| Ticket Journey | ✅ | ✅ | ✅ | ✅ |
| Dashboard | ✅ | ✅ | ✅ | ✅ |
| Agent Queue | ❌ | ✅ | ✅ | ✅ |
| Approve/Edit/Reject AI | ❌ | ✅ | ✅ | ✅ |
| Analytics Page | ❌ | ✅ | ✅ | ✅ |
| Knowledge Base | ❌ | ✅ | ✅ | ✅ |
| Admin Panel | ❌ | ❌ | ❌ | ✅ |
| Admin Queue | ❌ | ✅ | ✅ | ✅ |
| Security Feed | ❌ | ✅ | ✅ | ✅ |
| Simulation Mode | ❌ | ❌ | ❌ | ✅ |
| Trigger Retraining | ❌ | ❌ | ❌ | ✅ |

### 4.2 Subscription Tiers (End Users)

User accounts also carry a **subscription tier** that influences the AI confidence score and routing threshold.

| Tier | Routing Benefit | Trust Score |
|---|---|---|
| Free | Standard thresholds | 0.4 |
| Standard | Standard thresholds | 0.7 |
| Premium | Standard thresholds | 1.0 |
| Enterprise | Lower threshold (55% → AUTO_RESOLVE) | 1.0 |

Enterprise users benefit from automatic resolution at a lower confidence threshold because their descriptions are assumed to be more reliable.

---

## 5. Getting Started — Registration and Login

### 5.1 Creating a New Account

1. Navigate to the application URL. The landing page appears.
2. Click **Sign In** in the top navigation bar, then click the **Register** link on the login page.
3. The Registration form opens. Fill in the following fields:

| Field | Description | Validation |
|---|---|---|
| **Full Name** | Your full name | Required |
| **Email** | Work or personal email address | Required, must be a valid email, must be unique |
| **Password** | Account password | Required, minimum 8 characters |
| **Role** | Select your role: `user`, `agent`, `senior_engineer`, `admin` | Required |
| **Tier** | Subscription tier: `Standard`, `Premium`, `Enterprise` | Required |

4. Click **Create Account**.
5. On success, a toast notification reads *"Account created! Please log in."*
6. You are redirected to the Login page.

> **Note for Administrators:** Role selection during registration is unrestricted in the current build for demonstration purposes. In a production deployment, role assignment should be controlled by an administrator.

### 5.2 Logging In

1. Navigate to `/login`.
2. Enter your registered **Email** and **Password**.
3. Click **Sign In**.
4. On success, you are redirected to the **Dashboard**.
5. If credentials are incorrect, a red toast notification appears with the error message.

**Spinner Behaviour:** A spinning loader appears on the Sign In button while the request is in progress. Do not click the button again during this time.

### 5.3 Demo Accounts

The login page provides three one-click demo account buttons:

| Button | Email | Password | Role |
|---|---|---|---|
| User | user@ticketflow.ai | user123 | End User |
| Agent | agent1@ticketflow.ai | agent123 | Agent |
| Admin | admin@ticketflow.ai | admin123 | Admin |

Click any button to auto-fill the credentials, then click **Sign In**.

### 5.4 Logging Out

1. The left-hand sidebar shows your name and role at the bottom.
2. Click the **logout icon** (arrow pointing out of door) next to your name.
3. You are logged out and redirected to the login page.

---

## 6. Landing Page and Public Features

The public landing page at `/` is accessible without logging in. It serves as a product overview.

### 6.1 Sections

| Section | Description |
|---|---|
| **Hero** | Headline, tagline, and two call-to-action buttons: *Get Started* (→ register) and *See Demo* (→ login) |
| **Features** | Six feature cards describing the AI pipeline, confidence scoring, RAG, HITL routing, security detection, and analytics |
| **How It Works** | Step-by-step numbered flow: Submit → AI Pipeline → Confidence Score → Route → Resolve |
| **Pipeline Simulation** | Interactive animated diagram showing how a ticket passes through all 10 AI agents |
| **Footer** | Project information and links |

### 6.2 Navigation Bar

The landing page navbar contains:
- **TicketFlow AI** logo (links back to `/`)
- **Model Evaluation** link (→ `/model-evaluation`, public, no login required)
- **Sign In** button (→ `/login`)

---

## 7. Dashboard (All Roles)

The Dashboard is the first page shown after login. It provides a live overview of ticket activity and AI performance.

**URL:** `/dashboard`

### 7.1 KPI Cards (Top Row)

Four metric cards are displayed across the top:

| Card | Metric | Description |
|---|---|---|
| Total Tickets | Count | Total number of tickets in the system |
| Auto-Resolved | Percentage | Fraction of tickets resolved automatically by AI |
| SLA Breach Risk | Percentage | Current proportion of tickets at risk of breaching SLA |
| Avg Processing | Milliseconds | Average time taken by the AI pipeline per ticket |

### 7.2 Ticket Volume Chart

A 14-day area chart shows:
- **Blue line** — Total tickets submitted per day
- **Green line** — Auto-resolved tickets per day

Hover over any point to see the exact values for that date.

### 7.3 Routing Split Pie Chart

A donut pie chart breaks down how tickets are being routed:
- **Green** — AUTO_RESOLVE
- **Amber** — SUGGEST_TO_AGENT
- **Red** — ESCALATE_TO_HUMAN

A legend below the chart shows the count for each routing decision.

### 7.4 Category Bar Chart

A horizontal bar chart shows the top 6 ticket categories by volume. Each bar is a different colour.

### 7.5 Recent Tickets Feed

A scrollable list of the most recently submitted tickets is displayed. Each row shows:
- Ticket ID (blue monospace text)
- Subject (truncated)
- Category
- Priority badge
- Routing decision badge
- Confidence bar (visual score)

Click any row to open that ticket's detail page.

### 7.6 Live Notifications

If a new ticket arrives via WebSocket while the dashboard is open, it is prepended to the recent tickets list automatically without refreshing the page. A counter badge on the Agent Queue sidebar link also increments.

### 7.7 SLA Warning Banner

If any open ticket is within 20% of its SLA deadline, a yellow warning banner appears at the top of the page identifying the ticket ID, time remaining, category, and priority.

### 7.8 Error State

If the backend is unavailable (server sleeping, network error), an amber warning message is shown with a **Retry** button. The dashboard does not crash.

---

## 8. Submit Ticket (End User)

This is the primary function for end users.

**URL:** `/submit`

### 8.1 Ticket Submission Form

| Field | Type | Description | Validation |
|---|---|---|---|
| **Subject** | Text input | One-line summary of the problem | Required |
| **Description** | Textarea | Detailed description of the issue | Required, minimum 20 characters |
| **User Tier** | Dropdown | Standard / Premium / Enterprise | Required, defaults to Standard |
| **Attachments** | File upload | Screenshots or relevant images | Optional, multiple files accepted |

### 8.2 Description Quality Guidelines

The system validates the description before processing. Descriptions that cause validation errors:
- Fewer than 10 characters in total
- Keyboard mashing sequences (e.g., "qwerty", "asdfgh")
- More than 70% digits
- Less than 30% recognisable English words
- Excessive character repetition (e.g., "aaaaaaa")

Write a clear, specific description for the best AI response. Good examples:
- *"My VPN is not connecting since this morning. I get a timeout error after 30 seconds."*
- *"Cannot log in to the HR portal. Password reset email is not arriving in my inbox."*

### 8.3 Image Attachments

1. Click the **image upload area** or drag and drop files onto it.
2. Supported formats: PNG, JPG, JPEG, GIF, WEBP.
3. Multiple files can be selected at once.
4. Thumbnails of selected files appear below the upload area.
5. Remove an attachment by clicking the **×** button on its thumbnail.
6. Images are uploaded after the ticket is created. If the ticket submission succeeds but image upload fails, the ticket is still created and the system shows a warning.

### 8.4 Submitting the Ticket

1. Fill in all required fields.
2. Click the **Submit Ticket** button (blue, with a send icon).
3. A spinner appears on the button. **Do not click again.**
4. The AI pipeline runs in the backend (typically 1–4 seconds).
5. The form is replaced by the **AI Analysis Result** view.

### 8.5 AI Analysis Result View

After submission, the page shows a result card with:

**Status Banner:**
- Background colour and icon reflect the routing decision (green for AUTO_RESOLVE, amber for SUGGEST_TO_AGENT, orange for ESCALATE_TO_AGENT, red for ESCALATE_TO_HUMAN).
- Shows the ticket ID in blue monospace text.
- Shows routing decision and priority badges.

**AI Analysis Grid (2×2):**
| Field | Description |
|---|---|
| Category | Predicted IT support category (e.g., Auth, Network, Software) |
| Priority | Low / Medium / High / Critical |
| Sentiment | POSITIVE / NEUTRAL / NEGATIVE (detected from description tone) |
| SLA Breach Risk | Percentage chance of SLA breach |

**Confidence Score:**
A progress bar shows the composite confidence score (0–95%). Below it, a breakdown shows each component:
- Model probability contribution
- Similarity score contribution
- Keyword boost contribution
- Text quality contribution
- User tier contribution

**Generated AI Response:**
The LLM-generated response is displayed in a card with the heading "AI Generated Response." This is the solution suggested to the agent (or sent directly to the user if AUTO_RESOLVE).

**Similar Past Tickets:**
Up to 3 previously resolved tickets with high similarity to the current ticket are listed, showing their category, similarity percentage, and resolution summary.

**Action Buttons:**
- **Submit Another Ticket** — Resets the form for a new ticket.
- **View My Tickets** — Navigates to the personal ticket history page.

---

## 9. My Tickets (End User)

A personal history of all tickets submitted by the logged-in user.

**URL:** `/my-tickets`

### 9.1 Ticket List

Each ticket card shows:
- **Ticket ID** — Unique identifier in blue monospace (e.g., TKT-A3F2B1)
- **Status badge** — `open` (blue) or `resolved` (green)
- **Priority badge** — colour-coded (Low=grey, Medium=amber, High=orange, Critical=red)
- **Routing badge** — AUTO_RESOLVE, SUGGEST_TO_AGENT, ESCALATE_TO_AGENT, or ESCALATE_TO_HUMAN
- **Subject** — Truncated title
- **Category** — Predicted category and submission timestamp
- **Confidence bar** — Visual representation of AI confidence (right side)

Click any card to open the full Ticket Detail page.

### 9.2 New Ticket Button

A **+ New Ticket** button in the top-right corner navigates to `/submit`.

### 9.3 Empty State

If no tickets have been submitted yet, an empty state message is shown with an illustration and a **Submit Ticket** call-to-action button.

---

## 10. Ticket Detail Page

The most information-rich page in the system. Shows every piece of AI analysis for a single ticket.

**URL:** `/tickets/:ticket_id`

### 10.1 Header Section

| Element | Description |
|---|---|
| **Back Button** | Returns to the previous page |
| **Ticket ID** | Blue monospace identifier |
| **Routing Badge** | Colour-coded routing decision |
| **Priority Badge** | Colour-coded priority level |
| **Status Badge** | `open` (blue) or `resolved` (green) |
| **Subject** | Full ticket title |
| **Metadata** | Submission timestamp, category, user tier |

### 10.2 Description Panel

Shows the full original ticket description exactly as submitted by the user.

### 10.3 Attachments Panel

If the ticket has images attached, they are displayed as thumbnails. Click any thumbnail to open the full image in a new browser tab.

### 10.4 AI Generated Response Panel

The response generated by Mistral-Nemo via RAG is displayed in a formatted panel. If the agent is viewing this ticket, the response is editable (see Section 10.9).

### 10.5 AI Analysis Sidebar (Right Column)

A three-part sidebar shows detailed AI metrics.

**Confidence Breakdown:**

| Component | Weight | What It Measures |
|---|---|---|
| Model Probability | 40% | Softmax probability from the Logistic Regression classifier |
| Similarity Score | 15% | Cosine similarity to the closest past resolved ticket in ChromaDB |
| Keyword Boost | 20% | How many domain keywords from the predicted category appear in the text |
| Text Quality | 10% | Description quality (length, clarity, sentence structure) |
| Tier Trust | 10% | Reliability factor based on user subscription tier |

The composite score is shown as a percentage bar, followed by the routing decision and the system's routing reason (a one-line explanation, e.g., *"Ensemble: AUTO_RESOLVE at 87% confidence"*).

**SLA Information:**

| Field | Description |
|---|---|
| SLA Breach Probability | Percentage risk of SLA breach |
| SLA Deadline | Calculated deadline timestamp based on category + priority |
| Minutes Remaining | Live countdown (refreshed on page load) |

A red warning appears if SLA breach probability exceeds 75%.

**Security Analysis:**

Shown only if a security threat was detected:
- Threat type (e.g., phishing, malware, data_breach)
- Severity (critical / high / medium)
- Detection confidence
- List of indicators found (keywords or patterns)
- Recommended action
- Whether disguised attack patterns were detected

**Duplicate Detection:**

| Field | Description |
|---|---|
| Is Duplicate | Yes / No |
| Duplicate Of | Ticket ID if an exact duplicate exists |
| Is Possible Duplicate | Whether a similar ticket was found (similarity 85–95%) |

### 10.6 LIME Explanation Panel

The LIME (Local Interpretable Model-agnostic Explanations) panel shows which words in the description most strongly influenced the AI's category prediction.

**Positive features** (green) — words that pushed the prediction toward the predicted category.
**Negative features** (red/grey) — words that pulled the prediction away from the predicted category.

Each word is shown with its numerical weight. This allows agents to quickly verify whether the classification is reasonable.

### 10.7 Similar Tickets Panel

Up to 3 previously resolved tickets are listed, ranked by semantic similarity score. Each shows:
- Ticket ID
- Similarity percentage
- Category
- Resolution summary (truncated to 2 lines)

### 10.8 Ticket Journey Timeline

A visual timeline shows the phases the ticket has passed through:
- Submitted
- AI Processing
- Routing Decision
- Under Review (if assigned to agent)
- Resolved / Closed

Each completed phase is shown with a green checkmark and timestamp. The current phase is highlighted.

### 10.9 Agent Action Buttons (Agents and Admins Only)

If the logged-in user is an agent or admin and the ticket is not yet resolved, three action buttons appear:

| Button | Colour | Action |
|---|---|---|
| **Approve** | Green | Accepts the AI-generated response as-is. Marks ticket resolved. Stores the solution in ChromaDB for future RAG retrieval. |
| **Edit & Resolve** | Blue | Allows the agent to modify the generated response in a text area, then submits the edited version as the final resolution. |
| **Reject** | Red | Rejects the AI response. Requires a rejection reason. Ticket is flagged for full manual handling. |

**Approve Flow:**
1. Click **Approve**.
2. A confirmation spinner appears.
3. Toast: *"Ticket approved"*
4. Page redirects to the Agent Queue.

**Edit & Resolve Flow:**
1. Click the pencil icon or directly edit the response text in the text area.
2. Click **Edit & Resolve**.
3. Enter the edited response in the textarea that appears.
4. Click **Save & Resolve**.
5. Toast: *"Edited response sent!"*
6. Page redirects to the Agent Queue.

**Reject Flow:**
1. Click **Reject**.
2. An input field appears for a rejection reason.
3. Type the reason (optional but recommended).
4. Click **Confirm Reject**.
5. Toast: *"Ticket marked for manual resolution"*
6. Page redirects to the Agent Queue.

---

## 11. Ticket Journey Dashboard

A visual tracker showing the lifecycle of every ticket the logged-in user has submitted.

**URL:** `/journey`

### 11.1 Journey Cards

Each ticket is shown as a card containing:
- **Ticket ID** and journey phase badge
- **Submission timestamp**
- **Total duration** (time from submission to current state)
- **Assigned Agent** (name and department, shown if an agent is assigned)
- **Phase progress bar** — horizontal sequence of phase dots:
  - Grey dot = future phase not yet reached
  - Blue dot = current active phase
  - Green dot with checkmark = completed phase

### 11.2 Phase Types

| Phase | Description |
|---|---|
| `submitted` | Ticket received by the system |
| `ai_processing` | AI pipeline running |
| `routing_decision` | Routing decision made |
| `under_review` | Assigned to an agent for review |
| `resolved` | Ticket has been resolved |
| `closed` | Ticket archived |

### 11.3 Assigned Agent Information

If a ticket has been assigned to an agent, a mini agent card appears showing:
- Agent's avatar initial
- Full name
- Department

### 11.4 Summary Statistics

At the top of the page, four summary stats are shown:
- Total tickets
- Resolved count
- Average resolution time
- Tickets currently under review

---

## 12. Agent Queue (Agent / Admin)

The primary working view for support agents. Shows all tickets currently awaiting human review.

**URL:** `/queue`

**Access:** Agent, Senior Engineer, Admin roles only. Regular users are redirected to the Dashboard.

### 12.1 Queue Overview

A header shows the total number of tickets currently in the queue. A **Refresh** button (top right) manually reloads the queue. The queue also auto-refreshes whenever a new ticket arrives via WebSocket.

### 12.2 Queue Table Columns

| Column | Description |
|---|---|
| **Ticket ID** | Unique identifier (blue, monospace). Click the row to open the ticket. |
| **Subject** | Ticket title, truncated with tooltip on hover |
| **Category** | AI-predicted category (e.g., Auth, Network) |
| **Priority** | Colour-coded badge (Critical=red, High=orange, Medium=amber, Low=grey) |
| **Routing** | AI routing decision badge |
| **Confidence** | A slim progress bar showing the composite confidence score |
| **Sentiment** | POSITIVE / NEUTRAL / NEGATIVE |
| **SLA Risk** | Percentage chance of SLA breach. Red > 75%, Amber 50–75%, Grey < 50% |
| **Time** | Submission time (HH:MM:SS format) |

### 12.3 Clicking a Ticket

Click any row in the table to navigate to that ticket's full detail page (`/tickets/:id`), where the agent can Approve, Edit, or Reject the AI response.

### 12.4 Empty State

When all tickets have been handled, an empty state message *"Queue is empty — All tickets have been resolved!"* is displayed.

### 12.5 Live Updates

The queue listens for new tickets over WebSocket. When a new ticket arrives, the queue automatically reloads. The Agent Queue sidebar badge also shows a live count of unreviewed tickets.

---

## 13. Analytics Page (Agent / Admin)

Performance monitoring dashboard with charts and ML metrics.

**URL:** `/analytics`

**Access:** Agent, Senior Engineer, Admin roles only.

### 13.1 Top Metric Cards

| Metric | Description |
|---|---|
| **Auto-Resolve Rate** | Percentage of tickets resolved automatically in the last 30 days |
| **SLA Compliance** | Percentage of tickets resolved within their SLA deadline |
| **Category F1** | AI model's F1-score for category classification (from the last training run) |
| **Open Incidents** | Number of unresolved root cause alert incidents |

### 13.2 Confidence Distribution Chart

A bar chart showing how many tickets fell into each confidence score range (e.g., 0–10%, 10–20%, …, 90–100%) over the last 30 days. A healthy system shows most tickets in the 70–90% range.

### 13.3 SLA Compliance by Category Bar Chart

A multi-colour bar chart showing the SLA compliance rate (percentage of tickets resolved on time) for each of the 10 ticket categories. Categories with low bars indicate areas needing more staffing or model improvement.

### 13.4 Per-Category F1 Radar Chart

A radar (spider) chart showing the AI model's F1-score for each of the 10 ticket categories. All 10 categories are shown as axes. Scores close to 100% are ideal. This chart only appears if model performance data exists in the database.

### 13.5 Open Incident Alerts

If any active root cause alerts exist, they are listed below the charts. Each alert shows:
- **Severity badge** — P0 (critical) or P1 (high)
- **Category** — Which ticket category triggered the incident
- **Ticket count and time window** — e.g., "12 tickets / 30min" (a spike was detected)
- **Root cause hypothesis** — An AI-generated hypothesis about what is causing the spike
- **Common keywords** — Tags of the most frequent keywords in affected tickets

---

## 14. Knowledge Base (Agent / Admin)

A searchable repository of articles auto-generated from resolved tickets.

**URL:** `/knowledge`

**Access:** Agent, Senior Engineer, Admin roles only.

### 14.1 Article Count

The page subtitle shows the total number of auto-generated knowledge articles.

### 14.2 Search and Filter

- **Search box** — Type any keyword to filter articles by title or problem description. Results update instantly.
- **Category filter buttons** — Click any of the 11 category buttons (All, Network, Auth, Software, Hardware, Access, Billing, Email, Security, ServiceRequest, Database) to filter by category.

### 14.3 Article Cards

Each article card shows:
- **Article ID** — Grey monospace identifier
- **Category badge** — Blue
- **Difficulty badge** — Easy / Medium / Hard
- **Usage count** — How many times this article was retrieved during RAG (shown as "×N used")
- **Title** — Bold article heading
- **Problem description** — One-line summary

### 14.4 Expanding an Article

Click any article card to expand it and see:
- **Solution steps** — Numbered list of resolution steps
- **Tags / Keywords** — Highlighted tag chips
- **Resolution time estimate**
- **Created date**

Click again to collapse.

### 14.5 Empty State

If no articles match the current filter/search, an empty state message is shown: *"Articles appear automatically after tickets are resolved."*

---

## 15. Admin Panel

Central management hub for system health, model management, and knowledge base administration.

**URL:** `/admin`

**Access:** Admin role only.

### 15.1 Quick Access Cards (Top)

Three navigation cards link to sub-pages:

| Card | Destination | Description |
|---|---|---|
| **Admin Queue** | `/admin/queue` | Global monitoring view of all tickets |
| **Security Feed** | `/admin/security` | Threat detection centre |
| **Simulation Mode** | `/admin/simulation` | Load testing and ticket generation |

### 15.2 System Health Panel

Four health indicators show the live status of backend services:

| Service | Icon | Expected Status |
|---|---|---|
| MongoDB | Database icon | Online (green) |
| ChromaDB | Brain icon | Online (green) |
| Ollama | Zap icon | Online (green) — requires Ollama running locally |
| API | Server icon | Online (green) |

Each indicator shows a pulsing dot: green = Online, red = Offline or error.

**ChromaDB Statistics** (shown below the health panel):
- Number of resolved tickets in vector store
- Number of knowledge articles in vector store
- Number of attack patterns loaded

### 15.3 Model Versions Panel

A table listing all training runs in reverse chronological order:

| Column | Description |
|---|---|
| Run ID | Training run timestamp identifier |
| Trained At | Date and time of training |
| Category F1 | Macro F1-score for category classifier |
| Priority F1 | Macro F1-score for priority classifier |
| SLA AUC | ROC-AUC for SLA breach predictor |
| Status | Active (green) or Archived |

### 15.4 Trigger Retraining

The **Trigger Retraining** button (blue, with a brain icon) starts a background retraining job. This:
1. Retrains the category classifier (Logistic Regression) on accumulated feedback data.
2. Retrains the priority classifier (Random Forest).
3. Updates the SLA breach predictor.
4. Saves new model artifacts and creates a new model version entry.

A toast notification confirms: *"Retraining started in background. You'll be notified when complete."*

> **Note:** Retraining runs asynchronously. The page does not freeze. Retraining may take 30–120 seconds depending on data volume.

### 15.5 Knowledge Base Preview

The bottom section shows the 10 most recent knowledge base articles with the same card format as the Knowledge Base page. A **View All** link navigates to the full Knowledge Base.

---

## 16. Admin Queue

A global monitoring view showing all tickets across all users, not just those awaiting review.

**URL:** `/admin/queue`

**Access:** Admin and Agent roles.

### 16.1 Difference from Agent Queue

The Agent Queue (`/queue`) shows only tickets actively awaiting agent review. The Admin Queue shows **all tickets** in the system, including resolved and closed ones, with full AI analysis details. It is intended for oversight and audit rather than active resolution.

### 16.2 Columns

Same columns as the Agent Queue, with the addition of:
- **User** — Email address of the ticket submitter
- **Assigned Agent** — Agent assigned to the ticket (if any)
- **Status** — open / in_progress / resolved / closed

### 16.3 Filtering

A filter bar allows filtering by:
- Status (All / Open / In Progress / Resolved)
- Category
- Priority
- Date range

---

## 17. Security Feed (Admin / Agent)

Real-time security threat monitoring centre.

**URL:** `/admin/security`

**Access:** Admin and Agent roles.

### 17.1 Overview Statistics

Four stat cards at the top show:
- **Total Threats Detected** — Cumulative count of tickets flagged as security threats
- **Critical Threats** — Count of severity=critical incidents
- **High Threats** — Count of severity=high incidents
- **AI Detected** — Count of threats identified specifically by the LLM deep analysis stage

### 17.2 Filter Tabs

Filter the feed by threat level:
- **All** — Show all security-flagged tickets
- **Attack** — Confirmed threat detected
- **Suspicious** — Possibly suspicious but not confirmed
- **Normal** — Tickets that passed security checks without flags

Each tab shows a count badge of tickets in that category.

### 17.3 Threat Feed Table

Each row in the security feed shows:

| Column | Description |
|---|---|
| **Ticket ID** | Monospace identifier |
| **Threat Level Badge** | 🚨 Attack (red), ⚠️ Suspicious (amber), ✅ Normal (green) |
| **Threat Type** | Classification: SQL Injection, XSS, Brute Force, Phishing, Malware, Data Breach, Social Engineering, Insider Threat, Unauthorized Access, DDoS |
| **Severity** | critical (red) / high (amber) / medium (blue) / low (green) |
| **AI Badge** | 🤖 AI Detected — shown if Ollama deep analysis confirmed the threat |
| **Rule Tags** | Small coloured chips identifying which detection rules fired (e.g., sql_injection, suspicious_keywords) |
| **Timestamp** | When the ticket was submitted |
| **View Logs** | Button to open an audit log modal for the ticket |

### 17.4 Audit Log Modal

Clicking **View Logs** on any row opens a modal showing the complete audit trail for that ticket, including:
- Each AI pipeline stage's output
- Timestamps for each stage
- Model versions used
- Confidence score evolution

### 17.5 Real-Time Updates

The security feed updates automatically every 30 seconds. If a WebSocket push arrives for a new security-flagged ticket, it is prepended to the feed immediately.

### 17.6 Threat Type Descriptions

| Threat Type | Description |
|---|---|
| **Phishing** | Suspicious email, fake login page, credential harvesting attempt |
| **Malware** | Ransomware, virus, trojan, crypto miner, suspicious executable |
| **Data Breach** | Leaked records, compromised data, unauthorised data download |
| **Unauthorized Access** | Foreign IP login, privilege escalation, admin takeover |
| **Social Engineering** | Pretexting, impersonation, CEO fraud |
| **Insider Threat** | Data exfiltration to USB or personal email, policy violation |

---

## 18. Simulation Mode (Admin)

Automated ticket generation for load testing and demonstrating the AI pipeline under volume.

**URL:** `/admin/simulation`

**Access:** Admin role only.

### 18.1 Purpose

Simulation Mode generates synthetic tickets at a configurable rate and passes them through the full AI pipeline. This is used to:
- Demonstrate the system to stakeholders.
- Test AI pipeline performance under load.
- Populate the dashboard with ticket data for analytics.

### 18.2 Configuration

| Control | Type | Range | Description |
|---|---|---|---|
| **Speed Multiplier** | Slider | 0.5× to 5× | How fast tickets are generated. 1× = one ticket every ~5 seconds. 5× = one ticket per second. |
| **Max Tickets** | Number input | 1 to 500 | Maximum number of tickets to generate before auto-stopping. |

Both controls are disabled while a simulation is running.

### 18.3 Starting a Simulation

1. Set the desired speed and max tickets.
2. Click **▶ Start Simulation** (green button).
3. The button changes to **⏹ Stop Simulation** (red).
4. Live statistics appear on the page, refreshing every 3 seconds.

### 18.4 Live Statistics During Simulation

| Stat | Description |
|---|---|
| **Tickets Generated** | Running total of tickets created |
| **Running** | True / False — whether simulation is active |
| **Routing Breakdown** | Count per routing decision (AUTO_RESOLVE, SUGGEST_TO_AGENT, etc.) |
| **Category Distribution** | Count per ticket category |

### 18.5 Stopping a Simulation

Click **⏹ Stop Simulation** at any time. The simulation halts after the current ticket finishes processing. Statistics remain displayed after stopping.

---

## 19. Model Evaluation Page (Public)

An educational page explaining the ML model selection process and results.

**URL:** `/model-evaluation`

**Access:** Public (no login required).

### 19.1 Purpose

This page documents the research methodology behind ConfiTicketAI's classification models. It is designed for academic and technical audiences interested in the model comparison.

### 19.2 Content Sections

**Model Selector Tabs:**
Four model tabs are shown:
- Logistic Regression (selected / recommended — gold trophy icon)
- Gradient Boosting
- Random Forest
- Naive Bayes

Click any tab to view that model's metrics.

**Performance Metrics Table (per model):**

| Metric | Description |
|---|---|
| Accuracy | Overall percentage of correct predictions |
| Precision | Of predicted positives, how many were correct |
| Recall | Of actual positives, how many were detected |
| F1-Score | Harmonic mean of precision and recall |
| Training Time | Time to train the model on the dataset |

**Pros and Cons Section:**
For each model, a two-column list of advantages and disadvantages is shown.

**Why Chosen (Logistic Regression only):**
An explanatory paragraph justifying the selection of Logistic Regression for production use.

**Dataset Summary:**
- 10,000 training samples (synthetic IT support tickets)
- 70/15/15 train/validation/test split
- 10 ticket categories, 4 priority levels
- Mixed real + synthetic data for external validation

---

## 20. Understanding AI Analysis Results

This section explains every AI output field that appears across the system.

### 20.1 Ticket Categories

The AI classifies every ticket into one of 10 categories:

| Category | Typical Issues |
|---|---|
| **Network** | VPN not connecting, Wi-Fi outage, DNS failure, firewall issues, internet timeout |
| **Auth** | Forgotten password, account locked, 2FA problems, SSO failure, login errors |
| **Software** | Application crash, error codes, software bug, installation failure, performance issues |
| **Hardware** | Broken laptop, printer not working, monitor issues, peripheral failures |
| **Access** | Cannot access shared drive, permission denied, role not assigned |
| **Billing** | Invoice queries, payment failure, subscription cancellation, refund request |
| **Email** | Email not syncing, calendar issues, attachment problems, Outlook/Gmail errors |
| **Security** | Phishing email received, malware detected, suspicious login, data breach concern |
| **ServiceRequest** | New software request, hardware provision request, onboarding setup |
| **Database** | Query failure, database connection error, data corruption, slow query |

### 20.2 Priority Levels

| Priority | Colour | Typical SLA | Meaning |
|---|---|---|---|
| **Critical** | Red | 1–4 hours | System-wide outage or security breach affecting many users |
| **High** | Orange | 4–8 hours | Important service degraded, significant impact on user |
| **Medium** | Amber | 8–24 hours | Moderate impact, workaround available |
| **Low** | Grey | 24–72 hours | Minor inconvenience, no urgency |

### 20.3 Routing Decisions

| Decision | Badge Colour | What Happens Next |
|---|---|---|
| **AUTO_RESOLVE** | Green | Ticket is automatically marked as resolved. The AI response is sent directly. No agent action needed unless the user disputes it. |
| **SUGGEST_TO_AGENT** | Amber | Ticket appears in the Agent Queue with an AI-generated response pre-filled. Agent can approve with one click or modify before sending. |
| **ESCALATE_TO_AGENT** | Orange | Ticket appears in the Agent Queue flagged for full manual handling. No pre-filled response is used. |
| **ESCALATE_TO_HUMAN** | Red | Ticket is routed to a human specialist, bypassing the standard agent queue. Used for security incidents, very low confidence, or high SLA risk. |

### 20.4 Confidence Score

The confidence score is a number between **10% and 95%** (never 0% or 100%). It represents how certain the AI is about its classification and response.

| Score Range | Interpretation |
|---|---|
| 85% – 95% | Very high confidence. Likely AUTO_RESOLVE. |
| 70% – 84% | High confidence. Likely SUGGEST_TO_AGENT. |
| 50% – 69% | Moderate confidence. ESCALATE_TO_AGENT. |
| 10% – 49% | Low confidence. ESCALATE_TO_HUMAN. |
| 0% | Security override — ticket is always escalated regardless of confidence. |

### 20.5 Sentiment Labels

| Label | Meaning | Effect on Routing |
|---|---|---|
| **POSITIVE** | Polite, calm tone | May reduce confidence if category is an urgent one (e.g., Network, Security) |
| **NEUTRAL** | Factual, emotionless | No adjustment |
| **NEGATIVE** | Frustrated, urgent, or distressed tone | Priority may be boosted (e.g., Medium → High). Confidence reduced by 5–15%. |

If the user is detected as frustrated (NEGATIVE sentiment with high score), the system automatically boosts the ticket's priority by one level.

### 20.6 SLA Breach Probability

| Value | Colour | Meaning |
|---|---|---|
| > 75% | Red | High risk. Triggers automatic ESCALATE_TO_HUMAN override. |
| 50% – 75% | Amber | Moderate risk. Confidence is penalised slightly. |
| < 50% | Grey | Low risk. No routing impact. |

### 20.7 Override Rules

Certain conditions override the confidence-based routing regardless of the confidence score:

| Override | Trigger | Result |
|---|---|---|
| **Security Override** | Category = "Security" | Always ESCALATE_TO_HUMAN. Confidence shown as 0%. |
| **SLA Override** | SLA breach probability > 75% | Always ESCALATE_TO_HUMAN. |
| **Database Downgrade** | Category = "Database" and routing = AUTO_RESOLVE | Downgraded to SUGGEST_TO_AGENT (database changes require human verification). |
| **Enterprise Upgrade** | User tier = Enterprise AND confidence ≥ 55% | SUGGEST_TO_AGENT upgraded to AUTO_RESOLVE. |

---

## 21. Notifications and Real-Time Updates

### 21.1 WebSocket Connection

The system maintains a live WebSocket connection to the backend while you are logged in. The sidebar shows the connection status:

| Status | Icon | Meaning |
|---|---|---|
| **Live** | 📶 Green Wi-Fi icon | WebSocket is connected. Real-time updates are active. |
| **Offline** | 📵 Grey Wi-Fi-off icon | WebSocket is disconnected. Manual refresh needed. |

### 21.2 Types of Real-Time Notifications

| Notification Type | Who Sees It | Description |
|---|---|---|
| **New Ticket Alert** | Agents, Admins | A toast notification and sidebar badge increment appear when a new ticket is submitted. |
| **SLA Warning** | All users | A banner appears on the Dashboard when any open ticket is within 20% of its SLA deadline. |
| **Security Threat** | Admins | An alert is pushed to the Security Feed when a threat is detected. |
| **Root Cause Alert** | Admins, Agents | A notification appears when the background detector identifies a spike in a category. |

### 21.3 Toast Notifications

Toast messages appear in the bottom-right corner for action feedback:

| Colour | Meaning |
|---|---|
| Green ✅ | Success (ticket submitted, action approved, etc.) |
| Red ❌ | Error (validation failure, network error, etc.) |
| Amber ⚠️ | Warning (partial success, e.g., ticket created but image upload failed) |

Toasts disappear automatically after 4 seconds. They can be dismissed by clicking the ×.

---

## 22. Common Error Messages and Solutions

| Error Message | Cause | Solution |
|---|---|---|
| *"Invalid or expired token"* | Session has expired or JWT is invalid | Log out and log back in |
| *"Invalid credentials"* | Wrong email or password | Check email/password, use demo accounts to verify system is working |
| *"Please provide more details (at least 20 characters)"* | Ticket description too short | Write a more detailed description |
| *"Text too short. Please provide at least 10 characters"* | Description is nearly empty | Provide a meaningful problem description |
| *"Input appears to be keyboard mashing"* | Gibberish text detected (e.g., "qwerty", "asdfgh") | Write a real description of the problem |
| *"Unable to understand the text. Please use clear English"* | Less than 30% recognisable English words | Rephrase in clear English |
| *"Submission failed. Is the backend running?"* | Backend server is not reachable | Check backend is running (`python -m uvicorn main:app`), or wait if on a free-tier server |
| *"Could not reach the backend"* (Dashboard) | Backend unreachable | Click Retry button. If using a hosted free tier, the server may be waking up (takes ~30 seconds) |
| *"Failed to trigger retraining"* | Background retraining service error | Check backend logs. Ensure training data exists in `ml/data/` |
| *"Ticket not found"* | Ticket ID in URL does not exist | Check the URL. Navigate back to My Tickets. |
| *"Access denied. Required roles: admin"* | User attempted to access an admin-only page | Log in with an admin account |
| *"Queue is empty"* | No tickets currently awaiting review | This is normal. All tickets have been handled. |
| *"No articles found"* | Knowledge base is empty or search returned no results | Clear search/filter, or resolve some tickets to auto-generate articles |

---

## 23. Frequently Asked Questions

**Q: Why did my ticket get routed as ESCALATE_TO_HUMAN even though it was a simple question?**
A: Several automatic overrides can trigger ESCALATE_TO_HUMAN regardless of content: (1) The ticket was classified as the Security category — all security tickets are always escalated. (2) The SLA breach probability exceeded 75%. (3) The AI confidence score was below 50%, meaning the system could not classify the description reliably. Try submitting a more detailed description.

**Q: Why is the confidence score only 62% when my issue is clearly a Network problem?**
A: Confidence combines five factors. Even if the category is correct, a short description, absence of domain keywords, or low user tier can lower the score. Try including more specific technical details (e.g., error messages, the specific product or system affected).

**Q: Can I edit my ticket after submitting it?**
A: End users cannot edit submitted tickets. If the content needs correcting, submit a new ticket with the correct information and note in the description that it replaces a previous submission. Agents can edit the AI-generated response before resolving.

**Q: Why does the AI response sometimes not exactly match my issue?**
A: The response is generated by an LLM (Mistral-Nemo) using retrieved knowledge from past tickets. If no closely matching past ticket exists, the response may be more generic. Agents review the response before it is sent for non-auto-resolved tickets.

**Q: What happens to auto-resolved tickets if the solution was wrong?**
A: Auto-resolved tickets remain visible in My Tickets with status "resolved." If the solution did not work, submit a new ticket referencing the original ticket ID. The agent reviewing the new ticket can see the original resolution history.

**Q: Why is the Ollama health indicator showing "Offline"?**
A: Ollama must be running locally on port 11434 for LLM-based response generation. If Ollama is offline, the system falls back to retrieval-only responses (returning the most similar past solution without LLM rewriting). Start Ollama with `ollama serve` and ensure the Mistral-Nemo model is pulled.

**Q: How often are the ML models retrained?**
A: Models are retrained manually from the Admin Panel, or automatically when enough feedback accumulates (the auto-retrain trigger threshold is set in backend configuration). The Model Versions table in the Admin Panel shows all training runs and their performance metrics.

**Q: Why do some tickets show 100% per-category F1-scores in the Model Evaluation page?**
A: Those results are from the synthetic test set, where data is clean and category boundaries are well-defined. On real-world noisy data, the system is expected to achieve 85–92% accuracy, which still exceeds industry benchmarks.

**Q: Can I attach multiple screenshots to one ticket?**
A: Yes. The image upload component accepts multiple files simultaneously. Click the upload area and select multiple files using Ctrl+Click (Windows) or Cmd+Click (macOS), or drag and drop multiple files at once.

**Q: What is the purpose of the Simulation Mode?**
A: Simulation Mode is for administrators and developers to test the system under load without requiring real users to submit tickets. It auto-generates realistic synthetic tickets and routes them through the full AI pipeline, populating the dashboard and queue with data.

---

## 24. Glossary

| Term | Definition |
|---|---|
| **AI Pipeline** | The 10-step automated process that runs on every submitted ticket: NLP preprocessing → Sentiment analysis → Classification → Embedding → SLA prediction → Confidence scoring → HITL routing → LLM response generation → LIME explainability → Duplicate detection → Audit logging. |
| **APScheduler** | Background job scheduler that runs SLA checks every 2 minutes, root cause detection every 5 minutes, and escalation checks every 5 minutes. |
| **ChromaDB** | Vector database that stores embeddings of past resolved tickets and knowledge base articles for semantic similarity search. |
| **Confidence Score** | A weighted composite score (10%–95%) reflecting the AI system's certainty about its classification and routing decision. |
| **ECE** | Expected Calibration Error — a measure of how accurately the confidence score predicts actual accuracy. ConfiTicketAI's ECE is 0.1379 (13.79%), indicating mild under-confidence. |
| **F1-Score** | Harmonic mean of precision and recall. The primary metric used to evaluate the category classifier. |
| **HITL** | Human-in-the-Loop — the design pattern where the AI defers to a human when its confidence falls below a defined threshold. |
| **JWT** | JSON Web Token — the authentication token stored in the browser after login. Expires after a configured period (default: 24 hours). |
| **LIME** | Local Interpretable Model-Agnostic Explanations — a technique that explains which words in a ticket description most influenced the AI's classification decision. |
| **LLM** | Large Language Model — specifically Mistral-Nemo 7B running via Ollama, used to generate the support response text. |
| **Logistic Regression** | The machine learning algorithm used for category classification. Trained on 10,000 synthetic IT support tickets. Achieves 100% F1-score on the synthetic test set. |
| **Motor** | Async MongoDB driver used by the FastAPI backend. |
| **Ollama** | Local LLM inference server. Hosts the Mistral-Nemo model on the developer's machine (localhost:11434). |
| **Priority** | A four-level urgency classification: Low, Medium, High, Critical. Predicted by a Random Forest classifier. |
| **RAG** | Retrieval-Augmented Generation — the technique of retrieving relevant past tickets from ChromaDB before generating the LLM response, ensuring the response is grounded in known solutions. |
| **Random Forest** | The machine learning algorithm used for priority classification and SLA breach prediction. |
| **ROC-AUC** | Area Under the Receiver Operating Characteristic Curve — SLA predictor AUC is 0.73, indicating fair discrimination ability. |
| **Sentence Transformers** | The `all-MiniLM-L6-v2` model from Hugging Face, used to convert ticket text into 384-dimensional embedding vectors for ChromaDB storage and similarity search. |
| **SLA** | Service Level Agreement — the maximum time within which a ticket must be resolved, defined per category and priority. |
| **SLA Breach** | Occurs when a ticket is not resolved within its SLA deadline. The system predicts breach probability at ticket submission time. |
| **Sentiment Analysis** | Detection of the emotional tone of the ticket description: POSITIVE, NEUTRAL, or NEGATIVE. Uses a keyword-based fallback (Cardiff NLP RoBERTa model is implemented but disabled for speed). |
| **Subscription Tier** | A user attribute (Standard, Premium, Enterprise) that affects the confidence score and auto-resolve threshold. |
| **TF-IDF** | Term Frequency–Inverse Document Frequency — a numerical representation of text used as input features for the ML classifiers. |
| **Ticket ID** | A unique identifier assigned to each ticket in the format TKT-XXXXXX (alphanumeric). |
| **WebSocket** | A persistent connection between the browser and backend that enables real-time notifications without page refresh. |

---

*End of User Manual*

**Document prepared for:** Final Year B.Tech Computer Science — Black Book Submission
**System:** ConfiTicketAI (TicketFlow AI) v1.0
**Backend:** FastAPI 0.115 · Python 3.11 · MongoDB 7 · ChromaDB 0.5.23
**Frontend:** React 18.3 · Recharts · Framer Motion · Socket.io Client
