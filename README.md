#  Chatbot CLI (OpenAI API)

> A modular, reusable chatbot built with Python and OpenAI’s Responses API.

---

##  Features

*  Custom chatbot personalities (system prompts)
*  Conversation memory
*  Reset conversation anytime
*  Interactive CLI (terminal-based chat)
*  Graceful exit (`quit()` or Ctrl+C)
*  Secure API key handling with `.env`

---

##  Demo

Example session:

```bash
$ python main.py

Chatbot is ready! (type quit() to exit)

You: hello
Assistant: Hi there! How can I help you today?

You: tell me a joke
Assistant: Why did the programmer quit his job? Because he didn't get arrays.

You: quit()
Goodbye!
```

##  Demo

![Chatbot Demo](demo/screenshot.png)

---

##  Installation

```bash
git clone https://github.com/YOUR_USERNAME/chatbot-cli.git
cd chatbot-cli
pip install -r requirements.txt
```

---

##  Setup

Create a `.env` file in the root directory:

```env
OPENAI_API_KEY=your_api_key_here
```

---

##  Usage

Run the chatbot:

```bash
python main.py
```

---

##  Customizing the Assistant

Edit `main.py`:

```python
from chatbot import Chatbot

bot = Chatbot("You are a sarcastic assistant.")
bot.chat()
```

---

##  Project Structure

```
chatbot-cli/
│
├── chatbot.py        # Core chatbot logic
├── main.py           # Entry point
├── requirements.txt
├── .env.example
├── README.md
└── demo/
```

---

##  Future Improvements

* Add CLI arguments (`--model`, `--persona`)
* Save/load conversations
* Web interface (Flask or React)
* Streaming responses

---

##  Author

Jasper Nwogu
GitHub: https://github.com/kachjasper
