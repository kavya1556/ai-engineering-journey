🚀 AI Engineering Journey

A daily, hands-on engineering log documenting my progression from core LLM internals and APIs to FastAPI backends, Enterprise RAG, Autonomous AI Agents, and LLMOps.

🛠️ Tech Stack & Core Skills

• Languages & Backend: Python 3.12, FastAPI, Pydantic, Asyncio
• GenAI & LLM SDKs: Google GenAI SDK (Gemini), Prompt Engineering, Structured Outputs
• RAG & Search: Embeddings, Vector Databases (ChromaDB / Qdrant), Hybrid Search, Reranking
• AI Agents: LangGraph, Function Calling / Tool Use, Model Context Protocol (MCP)
• DevOps & Tools: Git, GitHub, Virtual Environments (venv), Docker

📂 Repository Structure & Progress Log


Day	Topic & Internal Concepts	Code / Notes
Day 1
	Environment Setup, venv, .gitignore & Secret Management	main.py
Day 2
	LLM APIs, Tokens, System Instructions & Temperature Control	day2_first_ai.py
Day 3
	Upcoming: LLM Internals (BPE Tokenization, Embeddings & Self-Attention)	—

📂 Repository Structure & Progress LogExport to Sheets

⚙️ How to Run Locally

Anyone can clone and test the scripts in this repository using their own API key:
1. Clone the repository:bash
git clone https://github.com/kavya1556/ai-engineering-journey.git
cd ai-engineering-journey
Use code with caution.
2. Create and activate a virtual environment:
	• Windows:bash
python -m venv venv
venv\Scripts\activate
Use code with caution.
	• Mac / Linux:bash
python3 -m venv venv
source venv/bin/activate
Use code with caution.
3. Install dependencies:bash
pip install -r requirements.txt
Use code with caution.
4. Set up environment variables:
Create a .env file in the root directory and add your Gemini API key:text
GEMINI_API_KEY="your_api_key_here"
Use code with caution.
5. Run a script:bash
python day2_first_ai.py
Use code with caution.
