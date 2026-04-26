# ⚖️ Bias Inspector

Bias Inspector is a full-stack, data-agnostic algorithmic fairness tool. Organizations and engineers use Bias Inspector to thoroughly inspect datasets and software models for hidden unfairness or discrimination before those systems impact real people.

## ✨ Key Features
- **Dataset Agnostic:** Upload any CSV. Dynamically assign your Sensitive Attributes, Target labels, and Predictions.
- **Deep Mathematical Analytics:** Calculates civil and algorithmic fairness guardrails out-of-the-box (Disparate Impact, Equal Opportunity Difference, Statistical Parity, Predictive Equality).
- **Gemini AI Auto-Detect:** Uses `gemini-2.5-flash` to automatically scan your CSV structure and figure out the input schemas without manual entry.
- **AI Advisory Engine:** Raw mathematical metrics are compiled and interpreted flawlessly by Gemini AI, outputting actionable bullet-points to fix discrimination in your models.
- **Raw Dataset Mode:** If your dataset lacks existing model predictions, simply enable "Raw Dataset Mode". The application builds and trains an entire Scikit-Learn Random Forest in milliseconds strictly to generate predictions and allow you to demo the bias inspector.

## 🛠️ Tech Stack
- **Frontend:** React, Vite, Vanilla CSS (Glassmorphism design sequence).
- **Backend:** FastAPI (Python), Pandas, Scikit-Learn, SQLAlchemy, SQLite.
- **AI:** Google GenAI SDK (`gemini-2.5-flash`).
- **Deployment:** Multi-stage Docker ready for Google Cloud Run.

---

## 🚀 Running Locally

### 1. Set Up Backend (FastAPI)
Open your terminal and navigate to the project directory:
```bash
cd backend
python -m venv venv

# Windows
.\venv\Scripts\activate
# Mac/Linux
source venv/bin/activate

pip install -r requirements.txt
```

Set your Gemini API Key in your environment:
```bash
# Windows
set GEMINI_API_KEY="your_api_key_here"

# Mac/Linux
export GEMINI_API_KEY="your_api_key_here"
```

Start the FastAPI server:
```bash
uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

### 2. Set Up Frontend (React/Vite)
Open a *new* terminal window:
```bash
cd frontend
npm install
npm run dev
```

Visit `http://localhost:5173` in your browser. The frontend will automatically route requests to your local Python server!

---

## 🏗️ System Architecture

Bias Inspector utilizes a decoupled, modern architecture designed to instantly pipeline user datasets through advanced statistical engines and Large Language Models.

```mermaid
graph TD
    A[Frontend: React & Vite UI] -->|Uploads CSV + Schema| B(Backend: Python FastAPI)
    
    B -->|User Triggers Auto-Detect| F[Google Gemini AI]
    F -->|Infers Schema via Column Headers| B
    
    B -->|Check Raw Dataset Mode| C{Are Predictions Missing?}
    C -->|Yes| D[Scikit-Learn Random Forest Auto-Trainer]
    D --> E
    C -->|No| E[Statistical Bias Engine]
    
    E -->|Computes TP, TN, Statistical Parity, etc.| G(Metrics JSON)
    G --> F
    F -->|Draws Mitigation Conclusions| H[JSON Response]
    
    G --> I[(SQLite / SQLAlchemy)]
    H --> I
    I -->|Returns Combined Analysis Run| A
```

## 📊 Project Documentation

All hackathon evaluation deliverables are bundled seamlessly into the local `./docs` directory:
- **[Project Pitch Deck](./docs/project_deck.md)** - Highlights the innovation, user experience, and impact of the tool.
- **[Problem Statement](./docs/problem_statement.md)** - The socio-technical reasoning addressing the "Black Box" dataset issue.
