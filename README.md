![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-green?logo=fastapi)
![Docker](https://img.shields.io/badge/Docker-Supported-blue?logo=docker)

# Adaptive Fitness AI Engine

An intelligent AI system that dynamically recalibrates plans using behavioral feedback loops and machine reasoning.

Instead of static training programs, this engine analyzes user behavior signals such as workout adherence, fatigue, sleep quality, and caloric deviation to automatically adjust future training recommendations.

The system combines deterministic state evaluation with LLM-powered reasoning to produce personalized training strategies and explain why adjustments occur.

---
# Purpose of the Project

This project demonstrates how adaptive AI systems can use behavioral feedback loops to generate personalized recommendations.

The goal is to illustrate how machine reasoning, evaluation systems, and language models can work together to build intelligent coaching systems.

---

# Future Improvements

- Long-term behavior trend detection
- Personalized training style learning
- Injury-aware workout generation

---

# Core Concept

```
User Behavior Input
        │
        ▼
┌─────────────────────┐
│  State Engine       │  ← Deterministic (no LLM)
│  Consistency Score  │
│  Fatigue Score      │
│  Recovery Score     │
└────────┬────────────┘
        │
        ▼
┌─────────────────────┐
│  Decision Layer     │
│  deload / maintain  │
│  ramp / rebuild     │
└────────┬────────────┘
        │
        ▼
┌─────────────────────┐
│  LLM Planning Layer │  ← GPT-4.1-mini
│  7-day plan         │
│  Coaching message   │
└─────────────────────┘
```

---

# Key Features

### Behavioral Tracking
The system evaluates user adherence signals including:

- Completed workouts
- Missed training days
- Sleep quality
- Muscle soreness
- Caloric deviations

### State Evaluation Engine
A deterministic scoring system calculates:

- **Consistency Score**
- **Fatigue Score**
- **Recovery Score**

These metrics quantify the user's training readiness.

### Decision Engine
Based on computed metrics, the system selects a training strategy such as:

- Deload
- Maintain
- Increase intensity
- Rebuild consistency

### AI Planning Layer
A language model generates updated workout plans while explaining the reasoning behind each adjustment.

### Adaptive Feedback Loop
The system continuously learns from updated behavior inputs to improve future recommendations.

---

# Example Scenario

If a user:

- Misses multiple workouts
- Sleeps poorly
- Reports high soreness
- Exceeds caloric targets

The system may automatically trigger a **deload strategy**, reducing workout intensity and prioritizing recovery.

Once consistency improves and fatigue decreases, the system may gradually **increase training intensity or volume**.

<img width="1217" height="398" alt="Screenshot 2026-03-05 at 11 31 21 PM" src="https://github.com/user-attachments/assets/e9e10ac5-0563-45d9-a40e-8071da71265e" />
<img width="1219" height="485" alt="Screenshot 2026-03-05 at 11 32 30 PM" src="https://github.com/user-attachments/assets/f8350cc9-7131-4cc8-8ed2-c0286af4b7b2" />
<img width="1225" height="443" alt="Screenshot 2026-03-05 at 11 32 59 PM" src="https://github.com/user-attachments/assets/9bd472e1-f33d-4e40-9662-d3adf7bdc722" />

---

## Tech Stack

| Layer | Technology |
|-------|-----------|
| API | FastAPI + Uvicorn |
| AI | OpenAI GPT-4.1-mini via LangChain |
| Memory | SQLChatMessageHistory (SQLite) |
| Validation | Pydantic v2 |
| Containers | Docker + Docker Compose |
| CI | GitHub Actions |

# Author

Petera Major  
Software Engineer | AI Systems Builder
