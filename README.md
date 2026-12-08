# AI Personal Assistant

A Python web app that uses the OpenAI API to answer questions and summarize emails.
Ideal for quick answers and for understanding long emails at a glance.

## Features

- 🤖 **AI-Powered:** uses OpenAI GPT for answers and summaries
- 💬 **Ask Anything:** type a question and get an instant response
- 📧 **Email Summarizer:** paste an email and get a 2-3 sentence summary
- 🎨 **Web Interface:** simple, clean UI built with Flask, HTML, CSS, and JavaScript
- ⏳ **Live Status:** shows a loading message while the AI is working

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/devgandhi01/ai-personal-assistant.git
cd ai-personal-assistant
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Set up your OpenAI API key

Create a `.env` file in the project root:

```bash
cp .env.example .env
```

Edit `.env` and add your OpenAI API key:

```
OPENAI_API_KEY=your_openai_api_key_here
```

Get your API key from the [OpenAI Platform](https://platform.openai.com/api-keys).

## Usage

1. Start the Flask server:

```bash
python main.py
```

2. Open your browser and go to:

```
http://localhost:5000
```

3. Type a question and click **Ask**, or paste an email and click **Summarize**.

## Project Structure

```
ai-personal-assistant/
├── main.py            # Flask app and routes
├── templates/
│   └── index.html     # Web page
├── static/
│   └── style.css      # Styling
├── requirements.txt   # Dependencies
└── .env.example       # Environment variable template
```

## Tech Stack

- Python, Flask
- OpenAI API
- HTML, CSS, JavaScript