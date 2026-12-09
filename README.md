# 🚀 Unified Free AI API Gateway

> **Combine free API quotas from Groq, Google Gemini, and OpenRouter into a single OpenAI-compatible endpoint with automatic fallback.**

[![Python](https://shields.io)](https://python.org)
[![FastAPI](https://shields.io)](https://tiangolo.com)
[![GitHub Stars](https://shields.io)](https://github.com)

---

## ✨ Why Use This?
Free AI APIs often hit rate limits (`429 Too Many Requests`). This gateway merges multiple free tiers into **one single Base URL & Master Key**—automatically switching providers when one runs out of quota.

### 🔥 Included Free Tiers

| Provider | Free Limit | Models |
| :--- | :--- | :--- |
| **Groq** | ~1.5M+ tokens/day | `llama-3.3-70b-versatile` |
| **Google AI Studio** | ~1,500 requests/day | `gemini-2.5-flash` |
| **OpenRouter** | 50–200 requests/day | `llama-3.3-70b-instruct:free` |

---

## ⚡ 1-Minute Cloud Deploy (Free)
1. Fork this repository.
2. Create a free Web Service on **[Render.com](https://render.com)** connected to this repo:
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `uvicorn main:app --host 0.0.0.0 --port $PORT`
3. Add these **Environment Variables**:
   - `MASTER_API_KEY` (Your custom password)
   - `GROQ_API_KEY`
   - `GEMINI_API_KEY`
   - `OPENROUTER_API_KEY`

---

## 🔌 Tool Integrations (Copy-Paste Ready)

### 🐍 Python (OpenAI SDK)
```python
from openai import OpenAI

client = OpenAI(
    base_url="https://onrender.com",
    api_key="YOUR_MASTER_API_KEY",
)

response = client.chat.completions.create(
    model="auto-free",
    messages=[{"role": "user", "content": "Hello!"}],
)
print(response.choices[0].message.content)
```

### 💻 Cursor IDE
```text
Settings -> Models -> Add Model
Model Name: auto-free
Base URL: https://onrender.com
API Key: YOUR_MASTER_API_KEY
```

### 🤖 Cline / Roo Code (VS Code)
```text
API Provider: OpenAI Compatible
Base URL: https://onrender.com
API Key: YOUR_MASTER_API_KEY
Model ID: auto-free
```

---

## ⭐ Support the Project
If this saves your API costs, please give this repo a **Star ⭐**!

