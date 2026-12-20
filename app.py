
import os
import tempfile
import streamlit as st
import speech_recognition as sr
import pyttsx3

from dotenv import load_dotenv
from langchain_cohere import ChatCohere
from langchain_core.messages import HumanMessage, AIMessage


# 1. Page configuration
st.set_page_config(
    page_title="AI Voice Chatbot",
    page_icon="🎙️",
    layout="centered"
)


# 2. Load Cohere API key
load_dotenv()

api_key = os.getenv("COHERE_API_KEY")

if not api_key:
    try:
        api_key = st.secrets["COHERE_API_KEY"]
    except Exception:
        api_key = None

if not api_key:
    st.error("Cohere API key not found. Check your Streamlit Secrets.")
    st.stop()


# 3. Connect to Cohere
@st.cache_resource
def create_llm():
    return ChatCohere(
        cohere_api_key=api_key,
        model="command-a-03-2025",
        temperature=0.7
    )

llm = create_llm()


# 4. Initialize chat history
# IMPORTANT: This must come before displaying chat messages.
if "chat_history" not in st.session_state:
    st.session_state["chat_history"] = []


# 5. Convert recorded voice to text
def transcribe_audio(audio_file):
    recognizer = sr.Recognizer()

    try:
        audio_file.seek(0)

        with sr.AudioFile(audio_file) as source:
            audio = recognizer.record(source)

        text = recognizer.recognize_google(audio)
        return text

    except sr.UnknownValueError:
        st.warning("Sorry, I couldn't understand your voice.")

    except sr.RequestError:
        st.error("Speech recognition service is unavailable.")

    except Exception as e:
        st.error(f"Audio error: {e}")

    return None


# 6. Generate AI response
def get_ai_response(user_text):
    try:
        messages = st.session_state["chat_history"].copy()
        messages.append(HumanMessage(content=user_text))

        response = llm.invoke(messages)
        answer = response.content

        st.session_state["chat_history"].append(
            HumanMessage(content=user_text)
        )

        st.session_state["chat_history"].append(
            AIMessage(content=answer)
        )

        return answer

    except Exception as e:
        st.error(f"Cohere error: {e}")
        return None


# 7. Convert AI response to audio

def speak_text(text):
    audio_path = None
    engine = None

    try:
        with tempfile.NamedTemporaryFile(
            suffix=".wav",
            delete=False
        ) as audio_file:
            audio_path = audio_file.name

        engine = pyttsx3.init(driverName="espeak")

        # Select an English voice if available
        voices = engine.getProperty("voices")

        for voice in voices:
            if "en" in voice.id.lower():
                engine.setProperty("voice", voice.id)
                break

        engine.setProperty("rate", 150)

        engine.save_to_file(text, audio_path)
        engine.runAndWait()
        engine.stop()

        if os.path.exists(audio_path) and os.path.getsize(audio_path) > 44:
            with open(audio_path, "rb") as audio_file:
                st.audio(audio_file.read(), format="audio/wav")
        else:
            st.warning("Could not generate speech audio.")

    except Exception as e:
        st.warning(f"Text-to-speech error: {e}")

    finally:
        if engine:
            try:
                engine.stop()
            except Exception:
                pass

        if audio_path and os.path.exists(audio_path):
            os.remove(audio_path)



# 8. Display application
st.title("AI Voice Chatbot")
st.write("Talk to your AI assistant or type a message below!")


# 9. Display previous chat messages
for message in st.session_state["chat_history"]:

    if isinstance(message, HumanMessage):
        with st.chat_message("user"):
            st.write(message.content)

    elif isinstance(message, AIMessage):
        with st.chat_message("assistant"):
            st.write(message.content)


# 10. Text chat
user_input = st.chat_input("Type your message here...")

if user_input:

    with st.chat_message("user"):
        st.write(user_input)

    with st.spinner("AI is thinking..."):
        reply = get_ai_response(user_input)

    if reply:
        with st.chat_message("assistant"):
            st.write(reply)

        speak_text(reply)


# 11. Voice chat
st.divider()
st.subheader("Voice conversation")

audio_file = st.audio_input("Record your voice")

if audio_file and st.button("Send voice message"):

    with st.spinner("Converting your voice to text..."):
        user_text = transcribe_audio(audio_file)

    if user_text:

        with st.chat_message("user"):
            st.write(user_text)

        with st.spinner("AI is thinking..."):
            reply = get_ai_response(user_text)

        if reply:
            with st.chat_message("assistant"):
                st.write(reply)

            speak_text(reply)


# 12. Clear chat
if st.button("Clear chat"):

    st.session_state["chat_history"] = []

    st.rerun()
