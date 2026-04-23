# 🌍 AI Travel Planner — Powered by CrewAI

A professional Multi-Agent AI system that generates beautiful
HTML travel guides automatically using CrewAI framework.

![Python](https://img.shields.io/badge/Python-3.11-blue)
![CrewAI](https://img.shields.io/badge/CrewAI-1.14.2-green)
![Flask](https://img.shields.io/badge/Flask-3.0-red)
![License](https://img.shields.io/badge/License-MIT-yellow)

---

## 🤖 Multi-Agent Architecture

    User Input (Web Form)
           ↓
    🔍 Researcher Agent
       Gathers destination info, attractions,
       food, weather, culture, costs
           ↓
    🗓️ Itinerary Planner Agent
       Creates day-by-day travel plan
       with timings and restaurant recommendations
           ↓
    🎨 HTML Writer Agent
       Generates beautiful responsive
       HTML travel guide page
           ↓
    📄 Final HTML Output (Browser)

---

## ✨ Features

- 🌐 Web Interface — Beautiful form-based input
- 🤖 3 AI Agents — Research, Planning, HTML Generation
- 📅 Day-by-Day Itinerary — Detailed timeline for each day
- 🍽️ Food Recommendations — Local dishes and restaurants
- 💡 Practical Tips — Transport, Safety, Currency, Language
- 💰 Cost Summary — Complete budget breakdown table
- 📱 Mobile Responsive — Works on all screen sizes
- ⚡ Real-time Loading — Progress tracking while agents work

---

## 🏗️ Project Structure

    travel-planner-crewai/
    │
    ├── src/
    │   └── travel_planner/
    │       ├── config/
    │       │   ├── agents.yaml      ← Agent definitions
    │       │   └── tasks.yaml       ← Task definitions
    │       ├── crew.py              ← CrewAI crew logic
    │       └── main.py              ← CLI entry point
    │
    ├── output/
    │   └── travel_plan.html         ← Generated travel guides
    │
    ├── app.py                       ← Flask web application
    ├── .env                         ← API keys (not in GitHub)
    ├── requirements.txt             ← Dependencies
    └── README.md                    ← This file

---

## 🚀 Quick Start

### 1. Clone the Repository

    git clone https://github.com/YOUR_USERNAME/travel-planner-crewai.git
    cd travel-planner-crewai

### 2. Create Virtual Environment

    py -3.11 -m venv venv
    venv\Scripts\activate

### 3. Install Dependencies

    pip install -r requirements.txt

### 4. Setup API Key

Create a .env file in root folder:

    GROQ_API_KEY=your_groq_api_key_here
    MODEL=groq/llama-3.3-70b-versatile

Get your free API key at: https://console.groq.com

### 5. Run Web App

    python app.py

Open browser: http://localhost:5000

---

## 🛠️ Tech Stack

| Technology   | Purpose                    |
|-------------|----------------------------|
| Python 3.11  | Core language              |
| CrewAI 1.14.2| Multi-agent orchestration  |
| Flask        | Web framework              |
| Groq LLM     | AI model llama-3.3-70b     |
| LiteLLM      | LLM connectivity           |
| HTML/CSS     | Frontend output            |

---

## 🤖 Agents Description

### 🔍 Researcher Agent
- Role: Expert Travel Researcher
- Goal: Gather comprehensive destination information
- Output: Detailed research report with 7 sections

### 🗓️ Itinerary Planner Agent
- Role: Professional Travel Itinerary Planner
- Goal: Create realistic day-by-day travel plans
- Output: Complete itinerary with timings and costs

### 🎨 HTML Writer Agent
- Role: Creative Travel Content Writer and HTML Developer
- Goal: Transform itinerary into beautiful HTML page
- Output: Single-file responsive HTML travel guide

---

## 📋 Requirements

    crewai
    crewai-tools
    python-dotenv
    litellm
    flask

---

## 🎓 Course Information

    Course     : TIES4911 Deep-Learning for Cognitive Computing
    Task       : Task 10-2 — CrewAI Multi-Agent Orchestration
    University : University of Jyväskylä, Finland
    Semester   : Spring 2026

---

## 📝 License

MIT License — feel free to use and modify!

---

Generated with ❤️ using CrewAI Multi-Agent System