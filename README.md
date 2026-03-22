# ADK‑Ollama 🚀🤖

A minimal example project that showcases how to build a **Google ADK** agent stack using **Ollama** models.

## Overview 🌟

The repository contains a tiny command‑line application that demonstrates:

🚀 * **Agent composition** – a `time_agent` that returns the current time and a `stock_price_agent` that retrieves a stock price via the `yfinance` library. The stock‑price agent delegates to the time agent when the user asks for the current time.
🔧 * **Tool integration** – each agent declares a Python function as a tool (`get_current_time`, `get_stock_price`) which the LLM can invoke.
🤖 * **Ollama model usage** – both agents run on the `ollama_chat/llama3.2:3b` model via the `LiteLlm` wrapper.
✨ * A simple entry point (`main.py`) that prints a greeting and can be extended to start the agent.

## Repository layout 📁

```
├── app/
│   ├── __init__.py          # package marker
│   ├── .env                 # (optional) environment variables for Ollama / API keys
│   └── agent.py             # definition of the agents and tools
├── main.py                  # tiny CLI entry point
├── pyproject.toml            # project metadata & dependencies
├── README.md                # you are reading this now
├── uv.lock                  # uv lock file for reproducible installs
└── .gitignore               # standard ignores
```

## Quick start ⚡

1️⃣ **Install dependencies** – the project uses `uv` for fast installation.
   ```bash
   uv sync  # creates a virtual environment and installs the deps from pyproject.toml
   ```
2️⃣ **Run the demo** – after installing, execute the script:
   ```bash
   python main.py
   # Expected output: "Hello from adk-ollama!"
   ```
3️⃣ **Use the agents** – import `root_agent` from `app.agent` in your own code and call `root_agent.run(prompt)` (refer to the Google ADK documentation for the exact API).

## Development notes 🛠️

* The project requires **Python 3.13+** as declared in `pyproject.toml`.
* Dependencies include:
  📦 * `google-adk` – the ADK framework.
  🔗 * `litellm` – lightweight LLM wrapper.
  🦙 * `ollama` – client library for local Ollama models.
  📈 * `yfinance` – fetches live stock data.
* The `LiteLlm` wrapper points to the local Ollama model `ollama_chat/llama3.2:3b`. Make sure you have Ollama installed and the model pulled:
  ```bash
  ollama pull llama3.2:3b
  ```

## Setup steps 🛠️

```bash
pip install google-adk
ollama llama3-3b
brew install uv
uv add google-adk litellm ollama openai yfinance dotenv
source .venv/bin/activate
adk create app
```

## License 📄

This example is provided under the MIT License – see the `LICENSE` file (if added) for details.
