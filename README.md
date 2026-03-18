# Mini Agent Orchestrator 🤖

A lightweight, event-driven agentic workflow built with **Python**, **FastAPI**, and **Google Gemini**. This system demonstrates a structured "Plan-then-Execute" architecture designed to handle complex natural language requests with robust error handling and asynchronous tool execution.

## 🏗️ Architecture Overview

The system is decoupled into three distinct layers to ensure maintainability and type safety:

1.  **The Planner (The Brain):** Uses Gemini-1.5-Flash with **Structured Output (JSON Mode)** to decompose raw user intent into a validated sequence of tasks (DAG). This prevents the common "chatty LLM" failure point where the model returns unstructured text.
2.  **The Orchestrator (The Heart):** A state-aware execution engine that iterates through the plan. It manages the asynchronous lifecycle of each task and monitors the health of the workflow.
3.  **Tool Registry (The Hands):** A pluggable collection of asynchronous mock functions. This separation allows for adding new capabilities (e.g., payment processing, DB lookups) without modifying the core engine logic.

## 🛡️ Key Architectural Choices

### 1. State & Async Task Management
Instead of a "fire and forget" approach, the Orchestrator maintains an execution log. Using Python’s `asyncio`, the system handles I/O-bound tasks (like simulated email delays) concurrently, ensuring the API remains responsive under load.

### 2. Reliable Guardrails (Circuit Breaker)
The assignment requires a 20% failure rate for order cancellations. 
* **Logic:** If `cancel_order` returns a failure state, the Orchestrator triggers an immediate **halt**. 
* **Safety:** This prevents downstream side effects, such as sending a "Success" email for a cancellation that actually failed in the database.

### 3. Handling LLM Unreliability
LLMs are non-deterministic. I mitigated this by:
* **Pydantic Validation:** Using Pydantic models to strictly enforce the schema of the LLM's plan. If the LLM returns invalid JSON, the system catches the error at the planning phase rather than crashing during execution.
* **System Prompting:** Using a specialized operational prompt to restrict the model's creativity to a fixed toolset.

### 4. Multi-LLM Compatibility
While this implementation uses Google Gemini for development, the orchestrator follows the OpenAI tool-calling standard. By simply swapping the base_url and api_key in the agent.py configuration, the system can be pointed to OpenAI's GPT-4o without any changes to the core orchestration logic.

## 🚀 Getting Started

### Prerequisites
* Python 3.9+
* Google Gemini API Key ([Get one here](https://aistudio.google.com/))

### Installation
1. Clone the repository and navigate to the root:
   ```bash
   git clone <your-repo-link>
   cd mini-agent-orchestrator

2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # Windows: venv\Scripts\activate

3. Install dependencies:
   ```bash
   pip install -r requirements.txt

4. Configure environment variables by creating a `.env` file in the root directory:
   ```bash
   GEMINI_API_KEY=your_gemini_api_key_here
   ```

5. Run the application:
   ```bash
   python -m app.main
   ```

The API will be available at `http://localhost:8000`.

## 🧪 Testing the Workflow

You can test the agent via the interactive Swagger UI at http://127.0.0.1:8000/docs or via cURL:

```bash
curl -X POST "http://127.0.0.1:8000/process" \
  -H "Content-Type: application/json" \
  -d '{"prompt": "Cancel order 12345 and email me the confirmation at user@example.com"}'
```
