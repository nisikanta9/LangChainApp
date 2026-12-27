## Live Demo
    [Try the Chatbot](https://langchainapp-5wuoazvjvxsctgrjwduwew.streamlit.app/)

# Smart Chatbot (LangChain + Gemini + Streamlit)

A simple AI chatbot built with **LangChain**, **Google Gemini**, and **Streamlit**.

## Features
- Clean web interface powered by Streamlit
- Uses LangChain (`ChatPromptTemplate`, `ChatGoogleGenerativeAI`, `StrOutputParser`)
- Environment variable support via `python-dotenv`

## Project Structure
```text
LangChainApp/
├── backend.py          # LangChain pipeline and Gemini model setup
├── ui.py               # Streamlit web interface
├── requirements.txt    # Python dependencies
├── .env.example        # Example environment variables
├── .gitignore          # Ignored files (.env, myenv/, __pycache__/)
└── README.md
```

## Setup & Installation

1. **Create and activate a virtual environment**
   ```bash
   python -m venv myenv
   ```
   - On Windows (PowerShell):
     ```powershell
     myenv\Scripts\Activate.ps1
     ```
   - On macOS / Linux:
     ```bash
     source myenv/bin/activate
     ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure environment variables**
   Copy `.env.example` to `.env` and add your Gemini API key:
   ```bash
   cp .env.example .env
   ```
   On Windows (PowerShell):
   ```powershell
   Copy-Item .env.example .env
   ```
   Then update `.env` with your actual `GOOGLE_API_KEY`.

4. **Run the app**
   ```bash
   streamlit run ui.py
   ```
