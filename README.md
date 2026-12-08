# LangChain Smart AI Chatbot

An AI-powered chatbot built with **LangChain**, **Groq (`llama-3.3-70b-versatile`)**, **Pydantic**, and **Streamlit**. The application classifies user queries by domain, routes them to specialized prompt templates, generates answers and summaries in parallel, and enforces strict structured outputs.

## Architecture & Workflow

```text
User Question (Streamlit UI)
       │
       ▼
[Stage 1: RunnableParallel]
 ├── Keep original "question"
 └── classifier_chain ──► Pydantic (RouteQuery) ──► "programming" | "math" | "general"
       │
       ▼
[Stage 2: RunnableParallel]
 ├── "category" pass-through
 ├── "main_answer" ──► RunnableBranch (Programming / Math / General Prompt)
 └── "summary_info" ──► summary_prompt (Summary & Keywords)
       │
       ▼
[Stage 3: Structured Output]
 └── final_structured_prompt ──► Pydantic (ChatResponse)
       │
       ▼
Streamlit Chat UI (Category, Confidence, Answer, Summary, Keywords)
```

### Core LangChain Components Used

- **`PromptTemplate`**: Modular templates in `prompts.py` for intent classification, domain-specific responses, summarization, and final formatting.
- **`RunnableBranch`**: Dynamically routes each question to a specialized Programming Assistant, Math Tutor, or General Assistant based on the classified category.
- **`RunnableParallel`**: Preserves context across pipeline stages and executes the main specialist response and summary/keyword generation simultaneously.
- **Pydantic Structured Output (`with_structured_output`)**:
  - `RouteQuery`: Constrains intent classification to `programming`, `math`, or `general`.
  - `ChatResponse`: Validates that every final response includes `category`, `answer`, `summary`, `keywords`, and `confidence`.

## Project Structure

```text
Langchain_Chatbot/
├── app.py              # Streamlit chat interface
├── chatbot.py          # Core LangChain pipeline (RunnableBranch & RunnableParallel)
├── prompts.py          # PromptTemplate definitions
├── schemas.py          # Pydantic models (RouteQuery & ChatResponse)
├── requirements.txt    # Project dependencies
├── .env.example        # Environment variable template
└── .gitignore          # Excludes .env, .venv, and cache files
```

## Setup & Installation

1. **Clone the repository:**

   ```bash
   git clone [https://github.com/Anikx01/Langchain_Chatbot.git](https://github.com/Anikx01/Langchain_Chatbot.git)
   cd Langchain_Chatbot
   ```

2. **Create and activate a virtual environment:**

   ```bash
   python -m venv .venv
   # Windows PowerShell:
   .venv\Scripts\Activate.ps1
   ```

3. **Install dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables:**
   Copy `.env.example` to `.env` and add your Groq API key:

   ```env
   GROQ_API_KEY=your_actual_groq_api_key
   ```

5. **Run the Streamlit app:**
   ```bash
   streamlit run app.py
   ```
