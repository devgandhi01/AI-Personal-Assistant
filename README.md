# AI Personal Assistant

A web app built with Python, Flask, and the OpenAI API. Ask questions and summarize emails.

## Features

- Ask any question and get an AI-generated answer
- Paste an email and get a 2-3 sentence summary
- Simple, clean web interface

## Tech Stack

- **Backend:** Python, Flask
- **AI:** OpenAI API (Responses API)
- **Frontend:** HTML, CSS, JavaScript

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/ai-personal-assistant.git
cd ai-personal-assistant
```

### 2. Create a virtual environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set up environment variables

Copy `.env.example` to a new file named `.env` and add your OpenAI API key:

```
OPENAI_API_KEY=your_openai_api_key_here
```

You can get a key from the [OpenAI dashboard](https://platform.openai.com/api-keys).

### 5. Run the app

```bash
python main.py
```

Open http://127.0.0.1:5000 in your browser.

## Project Structure

```
├── main.py            # Flask app and routes
├── templates/         # HTML templates
├── static/            # CSS
├── requirements.txt
└── .env.example
```

## Future Improvements

- Save chat history in a database
- Add user accounts
- Support more AI tasks (translation, rewriting, etc.)

## Note

The app runs in Flask debug mode for development. Do not use debug mode in production.