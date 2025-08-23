# ♻️ AI Waste Segregation + Impact Tracker

## 🌍 Overview
This project is built for **Global AI Buildathon 2025**.  
It is an **AI-powered waste segregation system** that classifies waste into categories (Plastic, Metal, Glass, Organic, Paper, E-Waste) and provides:

- **Eco-Harm Score** (environmental impact & decomposition years)  
- **Actionable advice** for safe disposal  
- **Gamification with Eco-Points & Badges** to encourage sustainable behavior  

Aligned with **UN SDGs**:
- SDG 11: Sustainable Cities & Communities  
- SDG 12: Responsible Consumption & Production  
- SDG 13: Climate Action  

---

## 🚀 Features
- AI Waste Classification using pre-trained ML models  
- Harm score mapping with **decomposition time & eco impact**  
- Gamification: Eco-Points, badges (Eco Beginner → Eco Warrior → Eco Hero)  
- Flask web app with simple upload & result display  
- Future Scope: Leaderboards, community challenges, AR-based real-time detection  

---

## 🛠️ Tech Stack
- **Python**  
- **Flask** (Backend + Routing)  
- **TensorFlow / PyTorch** (AI Model)  
- **HTML, CSS, Jinja2** (Frontend)  
- **JSON** (Harm Score data)  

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

### 1. Clone Repo
 ```bash
- git clone https://github.com/JosephJonathanFernandes/EcoSort-AI.git
- cd waste-segregation-ai

---

### 2. Create Virtual Environment
- python -m venv venv
- source venv/bin/activate    # Linux/Mac
- venv\Scripts\activate       # Windows

---

### 3. Install Dependencies
- pip install -r requirements.txt

---

### 4. Run App
- python run.py

---

- App runs on: http://127.0.0.1:5000

---

## 🎯 Demo Flow

- Upload an image of waste (plastic, paper, organic, etc.).

- AI classifies the type of waste.

- App shows Harm Score, decomposition time, and disposal advice.

- User earns Eco-Points and Badges for correct recycling actions.

---

##  🏆 Hackathon Impact

- This project goes beyond classification:

- Educates users about environmental harm.

- Motivates action through gamification.

- Promotes sustainability aligned with UN SDGs.
 
---

## 👩‍💻 Team

- Giselle – UI/UX and Frontend

- Pratik – ML Lead , Python Dev

- Joseph – Integration, Logic , Ideas , Version Control



---

## 📌 License

- MIT License – Free to use & modify