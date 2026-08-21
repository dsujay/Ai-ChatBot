[AI Chatbot — README.md](https://github.com/user-attachments/files/31304731/AI.Chatbot.README.md)
# 🤖 AI Chatbot

A simple AI chatbot built using **Python, Streamlit, LangChain, and Hugging Face**.

The chatbot uses **Meta Llama 3.1 8B Instruct** to generate responses and maintains the conversation history during the user's session.

## 🚀 Features

- 💬 Chat with an AI assistant
- 🤖 Uses Llama 3.1 8B Instruct
- 🧠 Maintains conversation history
- 🕘 Shows previous user questions in the sidebar
- 🗑️ Clear chat history option
- ⏳ Shows a loading spinner while generating responses
- ⚠️ Handles API errors without crashing the application
- 🌐 Simple and interactive Streamlit interface

## 🛠️ Technologies Used

- **Python**
- **Streamlit**
- **LangChain**
- **Hugging Face**
- **Llama 3.1 8B Instruct**
- **python-dotenv**

## 📁 Project Structure

```text
AI-Chatbot/
│
├── app.py
├── .env
├── requirements.txt
└── README.md
```

### `app.py`

Contains the complete Streamlit chatbot application.

### `.env`

Stores the Hugging Face API token.

Example:

```text
HUGGINGFACEHUB_API_TOKEN=your_api_token_here
```

**Do not upload your `.env` file to GitHub.**

Add it to `.gitignore`:

```text
.env
```

### `requirements.txt`

Contains the Python libraries required to run the project.

Example:

```text
streamlit
langchain
langchain-huggingface
python-dotenv
```

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/AI-Chatbot.git
```

Go inside the project folder:

```bash
cd AI-Chatbot
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Add your Hugging Face API token

Create a `.env` file in the project directory:

```text
HUGGINGFACEHUB_API_TOKEN=your_api_token_here
```

Replace `your_api_token_here` with your actual Hugging Face API token.

## ▶️ Run the Application

Run the following command:

```bash
streamlit run app.py
```

The application will open in your browser.

Usually, Streamlit runs at:

```text
http://localhost:8501
```

## 🧠 How It Works

The application follows this basic flow:

```text
User enters a question
        ↓
Streamlit receives the question
        ↓
Question is stored in session_state
        ↓
Question is converted into HumanMessage
        ↓
Chat history is sent to Llama 3.1
        ↓
AI generates a response
        ↓
Response is stored as AIMessage
        ↓
Conversation is displayed on the screen
```

## 💾 Chat History

The project uses:

```python
st.session_state.chat_history
```

to store the conversation during the current Streamlit session.

The history contains three types of messages:

```text
SystemMessage → Instructions for the AI
HumanMessage  → User's questions
AIMessage     → AI's responses
```

For example:

```text
SystemMessage
      ↓
HumanMessage: What is Python?
      ↓
AIMessage: Python is a programming language.
      ↓
HumanMessage: What is inheritance?
      ↓
AIMessage: Inheritance is...
```

This allows the chatbot to maintain context from previous messages.

## 📌 Sidebar Chat History

The sidebar displays only the questions asked by the user.

The application checks the chat history and selects messages of type:

```python
HumanMessage
```

The questions are then displayed in the sidebar.

Long questions are shortened to keep the sidebar clean.

Example:

```text
🕘 Chat History

1. What is Python?
2. Explain inheritance in...
3. What is polymorphism?
```

## 🗑️ Clear Chat

The **Clear Chat** button removes the previous conversation and starts a new chat.

The system instruction is kept:

```text
You are a helpful AI assistant
```

## 🔐 Security

Never upload your Hugging Face API token to GitHub.

Make sure `.env` is included in `.gitignore`:

```text
.env
```

If an API key is accidentally uploaded, revoke it immediately and create a new one.

## 📷 Application

You can add screenshots of your chatbot here after running the application.

For example:

```markdown
![AI Chatbot](screenshots/chatbot.png)
```

## 🔮 Future Improvements

Some possible improvements for this project are:

- Add streaming AI responses
- Add multiple chat sessions
- Save conversations to a database
- Add authentication
- Add dark/light mode
- Add file upload and document-based question answering
- Add RAG functionality
- Deploy the chatbot online

## 👨‍💻 Author

**Sujay Das**

This project was created as a learning project to understand:

- Streamlit
- LangChain
- Hugging Face
- LLM-based chat applications
- Session state and conversation history
