
import os
import json
import streamlit.components.v1 as components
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
    safe_text = json.dumps(text)

    html_code = f"""
    <div style="font-family: sans-serif;">
        <button id="speak"
            style="padding: 10px 18px; border-radius: 8px;
            border: none; background: #2563eb; color: white;
            cursor: pointer; margin-right: 8px;">
            🔊 Play AI Response
        </button>

        <button id="stop"
            style="padding: 10px 18px; border-radius: 8px;
            border: 1px solid #999; cursor: pointer;">
            Stop
        </button>
    </div>

    <script>
        const message = {safe_text};

        document.getElementById("speak").onclick = function() {{
            if (!("speechSynthesis" in window)) {{
                alert("Speech is not supported in this browser.");
                return;
            }}

            window.speechSynthesis.cancel();

            const speech = new SpeechSynthesisUtterance(message);
            speech.lang = "en-IN";
            speech.rate = 1;
            speech.pitch = 1;

            window.speechSynthesis.speak(speech);
        }};

        document.getElementById("stop").onclick = function() {{
            window.speechSynthesis.cancel();
        }};
    </script>
    """

    components.html(html_code, height=65)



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
