# 🥗 AI-Powered Diet Planner

An intelligent, personalized diet planning web application built with React and Flask, featuring ML-based food recommendations, an AI chatbot, push notifications, and smart meal tracking.

## 🌐 Live Demo

👉 **[https://diet-planner-git-main-bharathis-projects-99537074.vercel.app](https://diet-planner-git-main-bharathis-projects-99537074.vercel.app)**

---

## ✨ Features

- **User Authentication** — Secure registration and login
- **AI Chatbot** — Conversational diet assistant powered by NLP
- **ML Recommendations** — Personalized food suggestions based on health conditions
- **7-Day Meal Planning** — Auto-generate a full weekly diet plan
- **Calorie & Budget Tracking** — Plan meals within calorie goals and budget
- **Health Condition Support** — Tailored plans for diabetes, blood pressure, weight loss, and more
- **Push Notifications** — Meal reminders via browser push notifications
- **Veg / Non-Veg Filter** — Filter foods by dietary preference
- **Responsive UI** — Works on desktop and mobile with a modern dark glassmorphism theme

---

## 🛠 Tech Stack

### Frontend
- React.js
- Modern CSS (glassmorphism, dark theme)
- Progressive Web App (PWA) with Service Worker
- Push Notifications API

### Backend
- Python / Flask
- SQLite database
- Scikit-learn (ML recommendations)
- RESTful API with CORS

### Deployment
- Frontend + Backend: [Vercel](https://vercel.com)

---

## 📁 Project Structure

```
├── diet-planner-frontend/      # React frontend
│   ├── src/
│   │   ├── App.js              # Main React component
│   │   ├── App.css             # Styles
│   │   └── modern-colors.css   # Color theme
│   └── public/
│       └── sw.js               # Service worker (push notifications)
├── diet_planner/               # Flask backend
│   ├── app.py                  # Main Flask application
│   ├── chatbot_new.py          # AI chatbot logic
│   └── *.csv / *.pkl           # Food datasets and ML model
├── api/
│   └── index.py                # Vercel serverless entry point
├── vercel.json                 # Vercel deployment config
└── requirements.txt            # Python dependencies
```

---

## 🚀 Local Setup

### Backend
```bash
cd diet_planner
pip install -r requirements.txt
python app.py
# Runs on http://localhost:5000
```

### Frontend
```bash
cd diet-planner-frontend
npm install
npm start
# Runs on http://localhost:3000
```

---

## 📡 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/register` | User registration |
| POST | `/login` | User authentication |
| GET | `/foods/<meal_type>` | Get foods by meal type |
| POST | `/generate_plan` | Generate 7-day diet plan |
| POST | `/chat` | AI chatbot interaction |
| GET | `/recommendations` | ML-based food recommendations |

---

## 👤 Contributors

| Name | Role |
|------|------|
| **Bharathi** | Full Stack Developer — Designed and built the entire application |

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).
