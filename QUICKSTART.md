# Quick Start Guide - Landing Page Generator

## ⚡ 5-Minute Setup

### Step 1: Install Python Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Set Up Your LLM API

Choose the easiest option for you:

#### 🔵 Option 1: Ollama (Easiest - Local, Free)
1. Download Ollama from https://ollama.ai
2. Install it
3. Open terminal and run:
   ```bash
   ollama pull llama2
   ```
4. Ollama will start automatically on `http://localhost:11434`

The `.env` file is already configured for Ollama!

#### 🟡 Option 2: HuggingFace (Free, Cloud)
1. Get a free token from https://huggingface.co/settings/tokens
2. Edit `.env`:
   ```
   LLAMA_API_URL=https://api-inference.huggingface.co/v1
   HF_TOKEN=your_token_here
   MODEL_NAME=meta-llama/Llama-3.1-8B-Instruct
   ```

#### 🔴 Option 3: OpenAI (Paid, Best Quality)
1. Get API key from https://platform.openai.com/api-keys
2. Edit `.env`:
   ```
   LLAMA_API_URL=https://api.openai.com/v1
   OPENAI_API_KEY=your_key_here
   MODEL_NAME=gpt-4
   ```

### Step 3: Start the Server
```bash
python app.py
```

You should see:
```
Uvicorn running on http://0.0.0.0:8000
```

### Step 4: Open the Web Interface
1. Open `index.html` in your browser
2. Or visit http://localhost:8000/docs for API documentation

### Step 5: Generate Your First Landing Page!

Fill in the form:
- **Business Type**: "AI Software Company"
- **Audience**: "Enterprise customers"
- **Value Proposition**: "Automate repetitive tasks with our AI"
- **CTA**: "Start Free Trial"
- **Layout**: "SaaS"
- **Styling**: "CSS"
- **Pages**: Home, Features, Pricing

Click "Generate Landing Page" and wait 10-30 seconds!

---

## 🎯 Common Use Cases

### E-commerce Store
- Business Type: "E-commerce"
- Layout: "Agency"
- Pages: Home, Products, About, Contact
- Styling: "CSS"

### Web3 Crypto Project
- Business Type: "Blockchain Platform"
- Layout: "Web3"
- Styling: "Tailwind"
- Pages: Home, Whitepaper, Roadmap

### Consulting Agency
- Business Type: "Consulting Agency"
- Layout: "Agency"
- Pages: Home, Services, Case Studies, Contact
- Styling: "CSS"

---

## 📂 Output

The generated page includes:

**HTML**: 
- Semantic HTML5
- All content and structure
- Ready to use

**CSS**:
- Modern, responsive design
- Mobile-first approach
- All styling included

**JS**:
- Smooth scrolling
- Form handling
- Animations and interactivity

---

## 🔧 Troubleshooting

### "Connection refused" at startup
```
Error: Connection refused - Make sure API is running
```
→ Run `python app.py` first

### "API key not found"
```
ValueError: LLM API key not found
```
→ Check `.env` file and restart `python app.py`

### "Ollama not found"
```
Error: Connection refused http://localhost:11434
```
→ Download and run Ollama from https://ollama.ai

### "Slow generation"
→ Using a smaller model like `neural-chat` instead of `llama2` is faster

### "Long wait times"
→ Increase `max_tokens` in model.py or use OpenAI for faster responses

---

## 📊 API Response Format

```json
{
  "status": "success",
  "html": "<!DOCTYPE html>...",
  "css": "body { ... }",
  "js": "document.addEventListener(...)"
}
```

You can also download these separately from the web interface!

---

## 🎓 Next Steps

1. **Customize Output**: Edit `layouts.py` to add your own layout styles
2. **Fine-tune Model**: Update `finetune/dataset.jsonl` with your examples
3. **Deploy**: Use Docker or deploy to Cloud Run/Railway
4. **Integrate**: Use the `/generate` API endpoint in your own app

---

## 💡 Tips

- Use **Ollama** for fastest local development
- Use **OpenAI** for the best quality output
- Use **HuggingFace** for a free cloud option
- Longer, more specific descriptions = better results
- Test the API docs at `/docs` while the server runs

---

Happy generating! 🚀
