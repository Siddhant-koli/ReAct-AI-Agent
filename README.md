# ReAct-Based AI Agent using LangChain

## Project Overview

This project develops a ReAct-based AI agent using
LangChain, Qwen 2.5 and Streamlit.

The agent solves mathematical and multi-step reasoning
queries using a calculator tool.

## Technologies Used

- Python
- LangChain
- Ollama
- Qwen 2.5 (3B)
- Streamlit

## Features

- ReAct-based AI agent
- Calculator tool integration
- Multi-step mathematical reasoning
- Local LLM using Ollama
- Interactive Streamlit interface
- Displays tool execution and results

## Project Structure

ReAct_AI_Agent/
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore

## Installation

### 1. Clone the repository

git clone YOUR_GITHUB_REPOSITORY_URL

### 2. Navigate to project

cd ReAct_AI_Agent

### 3. Create virtual environment

python3 -m venv venv

### 4. Activate environment

source venv/bin/activate

### 5. Install dependencies

pip install -r requirements.txt

### 6. Install and download Qwen model

ollama pull qwen2.5:3b

### 7. Run application

streamlit run app.py

## Example Query

A shopkeeper purchases 20 products at Rs. 150 each
and sells each product at Rs. 200.

Calculate total investment, selling price and profit.

## Author

Siddhant Koli