# AI Expense Tracker 💰

An AI-powered expense tracker that allows users to add expenses using natural language.


## Project Description

Traditional expense trackers require manual entry of amount, category, date and description.

This project uses AI to understand user sentences and automatically extract expense details.

Example:

Input:

Spent 500 on petrol


Output:

Amount: 500
Category: Travel
Description: Petrol
Date: Current Date


## Features

- Add expense using natural language
- AI-based expense extraction
- Automatic category detection
- Date handling
- Store expenses in SQLite database
- View expense history
- Search expenses by date/category
- Total expense calculation
- Category-wise spending chart


## Technologies Used

- Python
- Streamlit
- SQLite
- Groq LLM
- Pandas


## Project Structure


dashboard.py
User interface and dashboard

ai.py
AI processing using Groq

database.py
SQLite database operations



## Installation

Clone repository:

```bash
git clone <repository-url>