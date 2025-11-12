import streamlit as st
import json
import requests
import re
import pyttsx3
import speech_recognition as sr
from streamlit_webrtc import webrtc_streamer, WebRtcMode, RTCConfiguration
import os
from datetime import datetime

# Page configuration
st.set_page_config(
    page_title="🎙️ Voice Weather Assistant",
    page_icon="🎙️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main {
        padding: 2rem;
    }
    .header {
        text-align: center;
        margin-bottom: 2rem;
    }
    .chat-container {
        background-color: #f0f2f6;
        border-radius: 10px;
        padding: 20px;
        margin: 10px 0;
    }
    .user-message {
        background-color: #e8f4f8;
        border-left: 5px solid #0078d4;
        padding: 15px;
        border-radius: 5px;
        margin: 10px 0;
    }
    .assistant-message {
        background-color: #f0f0f0;
        border-left: 5px solid #50c878;
        padding: 15px;
        border-radius: 5px;
        margin: 10px 0;
    }
    .plan-message {
        background-color: #fff8dc;
        border-left: 5px solid #ff9800;
        padding: 15px;
        border-radius: 5px;
        margin: 10px 0;
    }
    .tool-message {
        background-color: #ffe0e0;
        border-left: 5px solid #f44336;
        padding: 15px;
        border-radius: 5px;
        margin: 10px 0;
    }
    </style>
""", unsafe_allow_html=True)


class StreamlitVoiceAgent:
    """Voice Weather Assistant with Streamlit interface"""
    
    def __init__(self, ollama_base_url: str = "http://localhost:11434"):
        self.ollama_base_url = ollama_base_url
        self.model = "qwen3:1.7b"
        self.recognizer = sr.Recognizer()
        self.tts_engine = pyttsx3.init()
        self.tts_engine.setProperty('rate', 150)
        
        self.available_tools = {
            "get_weather": {
                "fn": self.get_weather,
                "description": "Takes a city name as an input and return the current weather for the city"
            },
            "run_command": {
                "fn": self.run_command,
                "description": "Takes a command as input to execute on system and returns the output"
            }
        }
        
        self.system_prompt = """You are a helpful voice assistant specialized in resolving user queries.
You work in a start, plan, action, observe mode.

You are currently running on Windows operating system so run commands accordingly.

For the given user query and available tools, plan the step by step execution.
Based on the planning, select the relevant tool from the available tools.
And based on the tool selection you perform an action to call the tool.
Wait for the observation and based on the observation from the tool call, resolve the user query.

Rules:
1. Follow the strict json output as per output schema 
2. Always perform one step at a time and wait for next input
3. Carefully analyze the user query.
4. Be concise and direct in your responses.

Output JSON format: 
{
    "step":"string",
    "content": "string",
    "function": "the name of the function if the step is the action",
    "input": "The input parameter for the function"
}

Available Tools:
- get_weather: Takes a city name as an input and return the current weather for the city
- run_command: Takes a command as input to execute on system and returns the output.

Example:
User Query: What is the weather of New York?
Output: {"step": "plan", "content": "The user is interested in the weather data of New York."}
Output: {"step": "plan", "content": "From the available tools I should call get_weather"}
Output: {"step": "action", "function": "get_weather","input": "New York"}
Output: {"step": "observe", "output": "12 degrees celsius"}
Output: {"step": "output", "content": "The weather for New York seems to be 12 degrees celsius"}
"""
    
    def get_weather(self, city: str) -> str:
        """Fetch weather information for a given city."""
        try:
            url = f"https://wttr.in/{city}?format=%C+%t"
            response = requests.get(url, timeout=5)
            
            if response.status_code == 200:
                return f"The weather in {city} is {response.text}"
            return "Could not fetch weather data"
        except Exception as e:
            return f"Error fetching weather: {str(e)}"
    
    def run_command(self, command: str) -> str:
        """Execute a system command."""
        try:
            result = os.system(command)
            return f"Command executed with result code: {result}"
        except Exception as e:
            return f"Error running command: {str(e)}"
    
    def record_audio(self) -> str:
        """Record audio from microphone and convert to text."""
        try:
            with sr.Microphone() as source:
                self.recognizer.adjust_for_ambient_noise(source)
                audio = self.recognizer.listen(source, timeout=10)
            
            text = self.recognizer.recognize_google(audio)
            return text
        except sr.UnknownValueError:
            return ""
        except sr.RequestError:
            return ""
        except Exception:
            return ""
    
    def speak(self, text: str) -> None:
        """Convert text to speech and play through speakers."""
        try:
            self.tts_engine.say(text)
            self.tts_engine.runAndWait()
        except Exception as e:
            print(f"Error in text-to-speech: {e}")
    
    def call_ollama(self, messages: list) -> str:
        """Call the Ollama API with the qwen3:1.7b model."""
        try:
            response = requests.post(
                f"{self.ollama_base_url}/api/chat",
                json={
                    "model": self.model,
                    "messages": messages,
                    "stream": False,
                    "format": "json"
                },
                timeout=30
            )
            
            if response.status_code == 200:
                result = response.json()
                return result.get("message", {}).get("content", "")
            else:
                return ""
        except Exception as e:
            print(f"Error calling Ollama: {e}")
            return ""
    
    def process_query(self, query: str) -> tuple[str, list]:
        """
        Process a user query through the agentic loop.
        
        Returns:
            Tuple of (final_response, conversation_steps)
        """
        messages = [
            {"role": "system", "content": self.system_prompt},
            {"role": "user", "content": query}
        ]
        
        conversation_steps = []
        max_iterations = 10
        iteration = 0
        
        while iteration < max_iterations:
            iteration += 1
            
            # Get response from Ollama
            response = self.call_ollama(messages)
            
            if not response:
                return "Sorry, I couldn't process your request.", conversation_steps
            
            # Parse the JSON response
            try:
                parsed_response = json.loads(response)
            except json.JSONDecodeError:
                json_match = re.search(r'\{[^{}]*\}', response)
                if json_match:
                    try:
                        parsed_response = json.loads(json_match.group())
                    except:
                        return "Sorry, I couldn't understand the response.", conversation_steps
                else:
                    return "Sorry, I couldn't understand the response.", conversation_steps
            
            messages.append({"role": "assistant", "content": response})
            
            step = parsed_response.get("step", "")
            
            if step == "plan":
                content = parsed_response.get("content", "")
                conversation_steps.append({"type": "plan", "content": content})
                continue
            
            elif step == "action":
                tool_name = parsed_response.get("function", "")
                tool_input = parsed_response.get("input", "")
                
                if tool_name in self.available_tools:
                    conversation_steps.append({"type": "action", "content": f"Calling {tool_name}({tool_input})"})
                    output = self.available_tools[tool_name]["fn"](tool_input)
                    
                    observation_msg = {
                        "role": "user",
                        "content": json.dumps({"step": "observe", "output": output})
                    }
                    messages.append(observation_msg)
                    conversation_steps.append({"type": "observation", "content": output})
                    continue
                else:
                    return f"Unknown tool: {tool_name}", conversation_steps
            
            elif step == "output":
                final_content = parsed_response.get("content", "")
                conversation_steps.append({"type": "output", "content": final_content})
                return final_content, conversation_steps
            
            else:
                continue
        
        return "Maximum iterations reached.", conversation_steps


# Initialize session state
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "agent" not in st.session_state:
    st.session_state.agent = StreamlitVoiceAgent()

# Main header
st.markdown("""
    <div class="header">
        <h1>🎙️ Voice Weather Assistant</h1>
        <p>An AI-powered voice assistant using Ollama's Qwen3 model</p>
    </div>
""", unsafe_allow_html=True)

# Sidebar configuration
with st.sidebar:
    st.header("⚙️ Configuration")
    
    ollama_url = st.text_input(
        "Ollama URL",
        value="http://localhost:11434",
        help="URL where Ollama is running"
    )
    
    if ollama_url != "http://localhost:11434":
        st.session_state.agent.ollama_base_url = ollama_url
    
    enable_voice = st.checkbox("Enable Voice Input/Output", value=True)
    
    auto_speak = st.checkbox("Auto-speak responses", value=True)
    
    st.divider()
    st.subheader("📝 Instructions")
    st.write("""
    1. **Voice Input**: Click the microphone button to record your question
    2. **Text Input**: Or type your question directly
    3. **Voice Output**: Response will be spoken if enabled
    4. **Tools**: Ask about weather or run commands
    """)
    
    if st.button("🗑️ Clear Chat History"):
        st.session_state.chat_history = []
        st.rerun()

# Main content area
col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("💬 Chat Interface")
    
    # Display chat history
    chat_container = st.container(height=400, border=True)
    with chat_container:
        for message in st.session_state.chat_history:
            if message["role"] == "user":
                st.markdown(f"""
                    <div class="user-message">
                    <strong>👤 You:</strong> {message["content"]}
                    </div>
                """, unsafe_allow_html=True)
            elif message["role"] == "assistant":
                st.markdown(f"""
                    <div class="assistant-message">
                    <strong>🤖 Assistant:</strong> {message["content"]}
                    </div>
                """, unsafe_allow_html=True)
            elif message["role"] == "plan":
                st.markdown(f"""
                    <div class="plan-message">
                    <strong>🧠 Thinking:</strong> {message["content"]}
                    </div>
                """, unsafe_allow_html=True)
            elif message["role"] == "action":
                st.markdown(f"""
                    <div class="tool-message">
                    <strong>🛠️ Action:</strong> {message["content"]}
                    </div>
                """, unsafe_allow_html=True)

with col2:
    st.subheader("🎤 Voice Input")
    
    if enable_voice:
        if st.button("🎙️ Record Voice", use_container_width=True):
            with st.spinner("🎤 Listening..."):
                user_input = st.session_state.agent.record_audio()
                if user_input:
                    st.success(f"Heard: {user_input}")
                else:
                    st.error("Could not recognize speech")
        else:
            user_input = None
    else:
        user_input = None

# Input section
st.divider()
st.subheader("📥 Input")

input_col1, input_col2 = st.columns([4, 1])

with input_col1:
    text_input = st.text_input("Ask me something...", placeholder="e.g., 'What is the weather in New York?'")

with input_col2:
    submit_button = st.button("Send 📤", use_container_width=True)

# Process input
if submit_button or user_input:
    final_input = user_input if user_input else text_input
    
    if final_input:
        # Add user message to history
        st.session_state.chat_history.append({
            "role": "user",
            "content": final_input
        })
        
        # Process the query
        with st.spinner("🔄 Processing..."):
            response, steps = st.session_state.agent.process_query(final_input)
        
        # Add steps to history
        for step in steps:
            st.session_state.chat_history.append({
                "role": step["type"],
                "content": step["content"]
            })
        
        # Add final response to history
        st.session_state.chat_history.append({
            "role": "assistant",
            "content": response
        })
        
        # Speak the response if enabled
        if enable_voice and auto_speak:
            st.session_state.agent.speak(response)
        
        st.rerun()
    else:
        st.warning("Please enter a question or record voice input")

# Footer
st.divider()
st.markdown("""
    <div style="text-align: center; color: gray; font-size: 12px;">
    <p>Powered by Ollama (Qwen3 1.7B) | Voice: pyttsx3 & speech_recognition</p>
    <p>Make sure Ollama is running: <code>ollama serve</code></p>
    </div>
""", unsafe_allow_html=True)
