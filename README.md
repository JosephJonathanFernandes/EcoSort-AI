# ♻️ EcoSort-AI: Waste Segregation & Impact Tracker

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python)
![Flask](https://img.shields.io/badge/Flask-Backend-green?logo=flask)
![HTML](https://img.shields.io/badge/HTML-Frontend-orange?logo=html5)
![CSS](https://img.shields.io/badge/CSS-Styling-blue?logo=css3)
![JavaScript](https://img.shields.io/badge/JavaScript-Interactive-yellow?logo=javascript)
![MIT License](https://img.shields.io/badge/License-MIT-yellow.svg)

## 🌍 Overview

**EcoSort-AI** is an AI-powered waste segregation system built for the **Global AI Buildathon 2025**.  
It classifies waste into categories (Plastic, Metal, Glass, Organic, Paper, E-Waste) and provides:

- **Eco-Harm Score**: Environmental impact & decomposition years
- **Actionable Disposal Advice**: Safe, sustainable recommendations
- **Gamification**: Earn Eco-Points & Badges for eco-friendly actions

**Aligned with UN SDGs:**
- SDG 11: Sustainable Cities & Communities
- SDG 12: Responsible Consumption & Production
- SDG 13: Climate Action

---

## 🚀 Features

- **AI Waste Classification** (Plastic, Metal, Glass, Organic, Paper, E-Waste)
- **Eco-Harm Score**: Decomposition time & environmental impact
- **Disposal Guidance**: Tailored advice for each waste type
- **Gamification**: Eco-Points, badges (Eco Beginner → Eco Warrior → Eco Hero)
  - *Example*: Recycling a plastic bottle = 20 harm points avoided → 20 EcoPoints earned!
- **Simple Flask Web App**: Upload, classify, and track impact
- **Future Scope**: Leaderboards, community challenges, AR-based detection

---

## ✨ Why EcoSort-AI?

**EcoSort-AI isn't just another recycling app.**  
It empowers users to make smarter, greener choices—turning everyday actions into measurable climate impact.  
Gamification, instant feedback, and SDG alignment make it perfect for hackathons, classrooms, and communities.

---

## Important Things

- **Clear SDG Impact**: Directly supports UN goals 11, 12, 13.
- **Gamified Learning**: Rewards eco-friendly actions, keeps users engaged.
- **Visual Analytics**: Real-time charts and badges for instant feedback.
- **Ready-to-Demo**: Simple setup, clean UI, and sample data included.

---

## 🌐 Public Repository

[GitHub Repository – EcoSort-AI](https://github.com/JosephJonathanFernandes/EcoSort-AI)

- Includes:  
  - 📖 Clear README with setup & usage instructions  
  - 🐍 All source code (.py files, Jupyter notebooks)  
  - 📦 requirements.txt listing all dependencies  
  - 📁 Dataset file or [Dataset Link](https://github.com/garythung/trashnet)  
  - 🎬 [Video Presentation (YouTube)](https://youtu.be/your_video_id)

---

## 🔗 Quick Links

- [Live Demo](https://yourapp.onrender.com)
- [Project Structure](#project-structure)
- [Features](#features)
- [Getting Started](#getting-started)
- [Team](#team)

---

## 📂 Project Structure

```
waste-segregation-ai/
├── app/
│   ├── __init__.py           # Flask app initialization
│   ├── routes.py             # App routes
│   ├── static/               # CSS, JS, images
│   ├── templates/            # HTML (UI)
│   └── utils/
│       ├── model.py          # ML model logic
│       └── harm_scores.json  # Eco-Harm data
├── model/                    # Trained model(s)
│   └── waste_classifier.h5
├── requirements.txt          # Dependencies
├── run.py                    # Entry point
├── README.md                 # Project docs
└── .gitignore                # Ignore unnecessary files
```

---

## ⚡ Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/JosephJonathanFernandes/EcoSort-AI.git
cd waste-segregation-ai
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
# Activate:
source venv/bin/activate    # Linux/Mac
venv\Scripts\activate       # Windows
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
python run.py
```

- App runs at: [http://127.0.0.1:5000](http://127.0.0.1:5000)

---

## 🎯 Demo Flow

1. **Upload** an image of waste (plastic, paper, organic, etc.)
2. **AI Classifies** the type of waste
3. **View Results**: Harm Score, decomposition time, disposal advice
4. **Earn Rewards**: Eco-Points & Badges for correct recycling actions

## 📸 Preview
![EcoSort Demo](static/demo.png)

---

## 🏆 Hackathon Impact

- **Beyond Classification**: Educates users about environmental harm
- **Motivates Action**: Gamification for sustainable behavior
- **Promotes Sustainability**: Aligned with UN SDGs

---

## 👩‍💻 Team

- **Giselle** – UI/UX & Frontend
- **Pratik** – ML Lead, Python Developer
- **Joseph** – Integration, Logic, Ideas, Version Control

---

## 🚀 Live Demo
[EcoSort-AI Online](https://yourapp.onrender.com)

## 📌 License

MIT License – Free to use & modify

---

## 📞 Contact & Support

Questions, feedback, or want to join the team?  
Open an issue or email josephfernandes273@gmail.com