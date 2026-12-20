

# AI Voice Chatbot

## Project Overview

AI Voice Chatbot is an interactive chatbot application that allows users to communicate with an AI assistant through both text and voice. It uses Cohere's language model to generate intelligent responses and provides browser-based text-to-speech functionality to read responses aloud.

The application is built using Python and Streamlit, providing a simple and user-friendly interface.

## live demo: https://aivoicechatbot-jaqobh8fdnvh74qemqf356.streamlit.app/

## Features

- **Text Chat:** Send text messages and receive AI-generated responses.
- **Voice Input:** Record voice messages directly through the browser.
- **Speech Recognition:** Convert recorded voice into text using SpeechRecognition.
- **AI-Powered Responses:** Generate conversational responses using the Cohere API.
- **Text-to-Speech:** Read AI responses aloud using the browser's built-in speech synthesis.
- **Conversation History:** Maintain conversation context during a session.
- **Clear Chat:** Clear the current conversation and start a new one.
- **Cloud Deployment:** Access the application through Streamlit Community Cloud.

## Technologies Used

- Python
- Streamlit
- Cohere API
- LangChain
- SpeechRecognition
- Browser Speech Synthesis
- HTML and JavaScript
- Git and GitHub

## Project Structure

```text
AI_Voice_Chatbot/
│
├── app.py
├── requirements.txt
├── packages.txt
├── .gitignore
├── README.md
└── .env
```

Note: The `.env` file is used for local development and should not be uploaded to GitHub.

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/ai_voice_chatbot.git
```

### 2. Navigate to the Project Directory

```bash
cd ai_voice_chatbot
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows:

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure the API Key

Create a `.env` file in the project directory and add your Cohere API key:

```env
COHERE_API_KEY=your_cohere_api_key
```

Keep your API key private. Never upload the `.env` file to GitHub.

### 7. Run the Application

```bash
streamlit run app.py
```

## Deployment

The application is deployed using Streamlit Community Cloud.

To deploy:

1. Push the project files to GitHub.
2. Open Streamlit Community Cloud.
3. Connect your GitHub repository.
4. Select `app.py` as the main application file.
5. Add the Cohere API key under the application's Secrets settings.

Example Streamlit Secret:

```toml
COHERE_API_KEY = "your_cohere_api_key"
```

## How to Use

1. Open the chatbot application.
2. Type a message in the chat input or record a voice message.
3. Click the voice message submission button to process your recording.
4. The chatbot generates an AI-powered response.
5. The browser's speech synthesis reads the response aloud when supported.
6. Use the Clear Chat button to start a new conversation.

## Future Improvements

- Support for multiple languages.
- Improved voice interaction and speech recognition.
- Customizable voice settings.
- Better conversation memory.
-
