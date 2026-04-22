# 📓 Journal App

A clean and modular journaling application built using **Python** and
**Streamlit**.

This app allows users to write daily journal entries, track moods, and
gain simple insights from their thoughts.

------------------------------------------------------------------------

## ✨ Features

-   📝 Add journal entries
-   😊 Mood tracking
-   📖 View all entries
-   🗑️ Delete entries
-   📊 Mood distribution analysis
-   💾 SQLite database storage
-   🎨 Custom styled UI (dark theme)

------------------------------------------------------------------------

## 🏗️ Project Structure

journal_app/ │ 
├── app.py \# Main Streamlit app (UI)
├── database.py \#Database connection + table creation 
├── models.py \# JournalEntry class(OOP) 
├── journal_service.py \# CRUD operations 
├── analysis.py \#Mood + keyword analysis │ 
├── utils/ │ 
	└── helper.py \# Utilityfunctions │ 
├── assets/ │ 
	└── styles.css \# Custom styling │ 
├── data/ │
	└── journal.db \# SQLite database │ 
└── README.md \# Project documentation

------------------------------------------------------------------------

## 🚀 How to Run

streamlit run app.py

------------------------------------------------------------------------

## 🧠 How It Works

-   Streamlit handles the user interface
-   SQLite stores journal entries locally
-   Service layer manages database operations
-   Analysis module extracts insights from entries
-   Helpers keep the code clean and reusable

------------------------------------------------------------------------

## 📊 Future Improvements

-   📈 Mood trends visualization over time
-   🔐 User authentication (login system)
-   ☁️ Cloud deployment
-   🧠 Advanced NLP (sentiment analysis)
-   🔎 Search and filtering UI

------------------------------------------------------------------------

## 💡 Learning Outcomes

This project demonstrates:

-   Modular Python project structure
-   Separation of concerns (UI, logic, data)
-   CRUD operations with SQLite
-   Basic data analysis
-   Streamlit app development

------------------------------------------------------------------------
## ❤️ Thank You For Using The Journal App

