import json
import requests
import os
import re
from typing import Dict, Any
import pyttsx3
import speech_recognition as sr


class VoiceWeatherAgent:
    """
    A voice-enabled weather assistant using Ollama's qwen3:1.7b model.
    Handles speech recognition, LLM reasoning, tool calls, and text-to-speech.
    """
    
    def __init__(self, ollama_base_url: str = "http://localhost:11434"):
        self.ollama_base_url = ollama_base_url
        self.model = "qwen3:1.7b"
        self.recognizer = sr.Recognizer()
        self.tts_engine = pyttsx3.init()
        self.tts_engine.setProperty('rate', 150)  # Speed of speech
        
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
        print(f"🛠️  Tool called: get_weather for {city}")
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
        print(f"🛠️  Tool called: run_command with {command}")
        try:
            result = os.system(command)
            return f"Command executed with result code: {result}"
        except Exception as e:
            return f"Error running command: {str(e)}"
    
    def record_audio(self, timeout: int = 10) -> str:
        """Record audio from microphone and convert to text."""
        try:
            print("🎤 Listening...")
            with sr.Microphone() as source:
                self.recognizer.adjust_for_ambient_noise(source)
                audio = self.recognizer.listen(source, timeout=timeout)
            
            print("🔄 Converting speech to text...")
            text = self.recognizer.recognize_google(audio)
            print(f"✓ You said: {text}")
            return text
        except sr.UnknownValueError:
            print("❌ Could not understand audio")
            return ""
        except sr.RequestError as e:
            print(f"❌ Error with speech service: {e}")
            return ""
        except Exception as e:
            print(f"❌ Error recording audio: {e}")
            return ""
    
    def speak(self, text: str) -> None:
        """Convert text to speech and play through speakers."""
        try:
            print(f"🔊 Speaking: {text}")
            self.tts_engine.say(text)
            self.tts_engine.runAndWait()
        except Exception as e:
            print(f"❌ Error in text-to-speech: {e}")
    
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
                print(f"❌ Ollama API error: {response.status_code}")
                return ""
        except Exception as e:
            print(f"❌ Error calling Ollama: {e}")
            return ""
    
    def process_query(self, query: str, callback=None) -> str:
        """
        Process a user query through the agentic loop.
        
        Args:
            query: The user's input query
            callback: Optional callback function to report steps
        
        Returns:
            The final response from the agent
        """
        messages = [
            {"role": "system", "content": self.system_prompt},
            {"role": "user", "content": query}
        ]
        
        max_iterations = 10
        iteration = 0
        
        while iteration < max_iterations:
            iteration += 1
            
            # Get response from Ollama
            response = self.call_ollama(messages)
            
            if not response:
                return "Sorry, I couldn't process your request."
            
            # Parse the JSON response
            try:
                parsed_response = json.loads(response)
            except json.JSONDecodeError:
                # Try to extract JSON from the response
                json_match = re.search(r'\{[^{}]*\}', response)
                if json_match:
                    try:
                        parsed_response = json.loads(json_match.group())
                    except:
                        return "Sorry, I couldn't understand the response."
                else:
                    return "Sorry, I couldn't understand the response."
            
            # Add assistant's response to messages
            messages.append({"role": "assistant", "content": response})
            
            step = parsed_response.get("step", "")
            
            if step == "plan":
                content = parsed_response.get("content", "")
                print(f"🧠 Plan: {content}")
                if callback:
                    callback(f"🧠 {content}")
                self.speak(content)
                continue
            
            elif step == "action":
                tool_name = parsed_response.get("function", "")
                tool_input = parsed_response.get("input", "")
                
                if tool_name in self.available_tools:
                    print(f"🛠️  Executing: {tool_name}({tool_input})")
                    output = self.available_tools[tool_name]["fn"](tool_input)
                    
                    # Add tool output to messages
                    observation_msg = {
                        "role": "user",
                        "content": json.dumps({"step": "observe", "output": output})
                    }
                    messages.append(observation_msg)
                    continue
                else:
                    return f"Unknown tool: {tool_name}"
            
            elif step == "output":
                final_content = parsed_response.get("content", "")
                print(f"🤖 Response: {final_content}")
                if callback:
                    callback(f"🤖 {final_content}")
                self.speak(final_content)
                return final_content
            
            else:
                # Continue the loop for other steps
                continue
        
        return "Maximum iterations reached."
    
    def run_voice_loop(self) -> None:
        """Run the agent in a continuous voice loop."""
        print("\n🎙️  Voice Weather Assistant Started!")
        print("Say 'exit' or 'quit' to stop.\n")
        self.speak("Voice weather assistant is ready. Please ask me something.")
        
        while True:
            # Get voice input
            user_input = self.record_audio()
            
            if not user_input:
                self.speak("Sorry, I didn't catch that. Could you please repeat?")
                continue
            
            if user_input.lower() in ["exit", "quit", "stop"]:
                self.speak("Goodbye!")
                break
            
            # Process the query
            print(f"\nProcessing: {user_input}\n")
            self.process_query(user_input)
            print("\n")


if __name__ == "__main__":
    agent = VoiceWeatherAgent()
    agent.run_voice_loop()
