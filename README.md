# Landing Page Generator

A powerful AI-driven landing page generator that creates complete HTML, CSS, and JavaScript landing pages based on user input and business requirements.

## 🚀 Features

- **User-Friendly Interface**: Beautiful web UI for generating landing pages
- **Multiple API Providers**: Support for Ollama, HuggingFace, OpenAI, and any OpenAI-compatible API
- **Flexible Styling**: Choose between CSS, Tailwind CSS, or shadcn/ui styles
- **Multiple Layouts**: SaaS, Web3, and Agency layouts
- **Complete Output**: HTML, CSS, and JavaScript code generation
- **Real-time Preview**: See your landing page rendered in real-time
- **Download Options**: Export HTML, CSS, and JS files separately

## 📋 Requirements

- Python 3.8+
- FastAPI
- OpenAI Python client
- An LLM API (Ollama, HuggingFace, OpenAI, etc.)

## 🛠️ Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure Your LLM API

Copy `.env.example` to `.env` and configure it:

```bash
cp .env.example .env
```

Choose one of these options:

**Option A: Using Ollama (Local, Free)**
```
LLAMA_API_URL=http://localhost:11434/v1
LLAMA_API_KEY=ollama
MODEL_NAME=llama2
```

**Option B: Using HuggingFace Inference API**
```
LLAMA_API_URL=https://api-inference.huggingface.co/v1
HF_TOKEN=your_huggingface_token_here
MODEL_NAME=meta-llama/Llama-3.1-8B-Instruct
```

**Option C: Using OpenAI**
```
LLAMA_API_URL=https://api.openai.com/v1
OPENAI_API_KEY=your_openai_api_key_here
MODEL_NAME=gpt-4
```

### 3. Install and Run Ollama (if using local option)

If you want to use Ollama locally:

1. Download Ollama from https://ollama.ai
2. Install and run it
3. Pull a model: `ollama pull llama2` (or `ollama pull neural-chat` for faster generation)
4. It will run on `http://localhost:11434`

## 🎯 Running the Application

### Start the API Server

```bash
python app.py
```

The API will start at `http://localhost:8000`

### Access the Web Interface

Open `index.html` in your browser to use the generator, or visit:
- API Documentation: `http://localhost:8000/docs`
- Swagger UI: `http://localhost:8000/redoc`

## 📖 How to Use

1. **Fill the Form**:
   - Business Type: What you're building (SaaS, E-commerce, Agency, etc.)
   - Target Audience: Who your customers are
   - Value Proposition: What makes you unique
   - Call-to-Action: What should users do (Sign Up, Get Started, etc.)

2. **Choose Design Options**:
   - Layout Style: SaaS (focused on features), Web3 (blockchain), or Agency (services)
   - Styling Mode: CSS (responsive), Tailwind (utility-first), or shadcn (component-based)
   - Pages: Select which pages to include (Home, Features, Pricing, About, Contact)

3. **Generate**: Click "Generate Landing Page"

4. **Preview & Download**:
   - View HTML, CSS, and JS in separate tabs
   - See rendered preview
   - Download files individually

## 📁 Project Structure

```
landingpage gen/
├── app.py              # FastAPI server (main entry point)
├── model.py            # LLM API integration
├── prompt.py           # Prompt building logic
├── schemas.py          # Data models (Pydantic)
├── utils.py            # Utility functions
├── validator.py        # Output validation
├── layouts.py          # Layout templates
├── index.html          # Web interface
├── requirements.txt    # Python dependencies
├── .env.example        # Environment configuration template
└── finetune/
    ├── finetune.py     # Fine-tuning script
    └── dataset.jsonl   # Training data
```

## 🔧 API Endpoints

### POST /generate

Generate a landing page.

**Request:**
```json
{
  "business_type": "SaaS",
  "audience": "Startups and Small Businesses",
  "value_proposition": "The fastest way to build web applications",
  "cta": "Start Free Trial",
  "layout": "saas",
  "style_mode": "css",
  "pages": ["home", "features", "pricing"]
}
```

**Response:**
```json
{
  "status": "success",
  "html": "<!DOCTYPE html>...",
  "css": "body { ... }",
  "js": "document.addEventListener(...)"
}
```

### GET /

Server info and documentation links.

## 🎨 Customization

### Adding Custom Layouts

Edit `layouts.py` to add new layout templates:

```python
LAYOUTS = {
    "custom_layout": """
    Hero:
    - Your custom description
    ...
    """
}
```

### Modifying the Prompt

Edit `prompt.py` to change how prompts are built and sent to the LLM.

### Changing Style Modes

Add new styling options in `prompt.py`:

```python
STYLE_MODES = {
    "custom_css": "Your custom CSS instructions..."
}
```

## 🐛 Troubleshooting

### "LLM API key not found"
- Ensure you have a `.env` file with proper credentials
- Check that one of these is set: `LLAMA_API_KEY`, `HF_TOKEN`, or `OPENAI_API_KEY`

### "Connection error"
- Verify the API is running: `python app.py`
- Check the base URL matches your API configuration
- For Ollama: ensure it's running and accessible at `http://localhost:11434`

### "Generated HTML is incomplete"
- The LLM might have hit the max token limit
- Try a shorter value proposition or fewer pages
- Use a larger model if available

### "CORS errors in browser"
- CORS is already enabled in app.py
- Make sure you're accessing the API from the correct origin

## 📚 Fine-tuning (Optional)

To improve results, you can fine-tune the model on your own data:

```bash
python finetune/finetune.py
```

Edit `finetune/dataset.jsonl` with your training examples.

## 🚀 Deployment

### Using Docker

Create a `Dockerfile`:

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "app.py"]
```

Build and run:

```bash
docker build -t landingpage-gen .
docker run -p 8000:8000 --env-file .env landingpage-gen
```

### Using Railway, Heroku, or Cloud Run

1. Push code to GitHub
2. Connect your repository
3. Set environment variables in the platform
4. Deploy

## 📝 License

This project is open source and available under the MIT License.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues.

## 📞 Support

For issues, questions, or suggestions, please open an issue in the repository.

---

**Happy landing page generating! 🎉**
