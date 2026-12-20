# AI Voice Chatbot

An AI-powered voice chatbot built using Python, Streamlit, LangChain, and Cohere. Users can interact with the chatbot through text or voice and receive AI-generated responses.

live demo: https://aivoicechatbot-jaqobh8fdnvh74qemqf356.streamlit.app/


## Features

- Text-based conversation with AI.
- Voice input through the browser microphone.
- Speech-to-text using SpeechRecognition.
- AI-generated responses powered by Cohere.
- LangChain integration.
- Text-to-speech using pyttsx3.
- Simple and interactive Streamlit interface.

## Technologies Used

- Python
- Streamlit
- LangChain
- Cohere API
- SpeechRecognition
- pyttsx3
- Python-dotenv

## Installation

1. Clone this repository:

   ```bash
   git clone YOUR_GITHUB_REPOSITORY_URL
   ```

2. Navigate to the project folder:

   ```bash
   cd AI_Voice_Chatbot
   ```

3. Install the required dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file in the project folder and add the Cohere API key:

   ```text
   COHERE_API_KEY=your_api_key_here
   ```

5. Run the application:

   ```bash
   streamlit run app.py
   ```

## How to Use

1. Open the chatbot application.
2. Type a message or record your voice.
3. The chatbot processes your message and generates an AI response.
4. Listen to the response using text-to-speech.

## API Key Configuration

The application uses the developer's Cohere API key.

For local development, the API key is stored in a `.env` file.

For deployment, the API key is stored securely in Streamlit Cloud Secrets.

Users do not need to provide their own API keys.

## Security

- API keys should never be uploaded to GitHub.
- The `.env` file is excluded using `.gitignore`.
- API credentials are stored securely using environment variables and Streamlit Secrets.


Developed as an AI chatbot project using Python and modern AI technologies.
