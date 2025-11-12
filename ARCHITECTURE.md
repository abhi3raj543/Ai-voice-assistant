# 🏗️ System Architecture

## High-Level Architecture

```
┌──────────────────────────────────────────────────────────────┐
│                    USER INTERFACE LAYER                       │
├──────────────────────────────────────────────────────────────┤
│                                                               │
│  ┌─────────────────────┐      ┌──────────────────────────┐  │
│  │                     │      │                          │  │
│  │   STREAMLIT UI      │      │   TERMINAL INTERFACE     │  │
│  │   (http://         │      │   (Command Line)         │  │
│  │    localhost:8501) │      │                          │  │
│  │                     │      │  • Microphone Recording  │  │
│  │  • Voice Button     │      │  • Text Input            │  │
│  │  • Text Input       │      │  • Voice Output          │  │
│  │  • Chat History     │      │                          │  │
│  │  • Config Panel     │      │                          │  │
│  │  • Status Display   │      │                          │  │
│  │                     │      │                          │  │
│  └────────────┬────────┘      └──────────┬───────────────┘  │
│               │                          │                   │
└───────────────┼──────────────────────────┼───────────────────┘
                │                          │
┌───────────────┼──────────────────────────┼───────────────────┐
│               ▼              VOICE I/O LAYER         ▼        │
├──────────────────────────────────────────────────────────────┤
│                                                               │
│  ┌──────────────────────┐          ┌────────────────────┐  │
│  │  SPEECH RECOGNITION  │          │  TEXT-TO-SPEECH    │  │
│  │  (speech_recognition │          │  (pyttsx3)         │  │
│  │   + Google API)      │          │                    │  │
│  │                      │          │  • Generate Audio  │  │
│  │  • Record from Mic   │          │  • Play via Speaker│  │
│  │  • Convert to Text   │          │  • Configurable    │  │
│  │  • Error Handling    │          │    Speed           │  │
│  └──────────┬───────────┘          └────────┬───────────┘  │
│             │                               │                │
└─────────────┼───────────────────────────────┼────────────────┘
              │                               │
              │  Text Query                   │ Text Response
              │  (User Input)                 │ (AI Output)
              │                               │
┌─────────────▼───────────────────────────────▼────────────────┐
│                   CORE AI ENGINE LAYER                        │
├──────────────────────────────────────────────────────────────┤
│                                                               │
│          ┌─────────────────────────────────────────┐        │
│          │    AGENTIC REASONING LOOP               │        │
│          │                                         │        │
│          │  ┌─────────────────────────────────┐  │        │
│          │  │ 1. PLAN 🧠                      │  │        │
│          │  │    - Analyze user query         │  │        │
│          │  │    - Decide tools to use        │  │        │
│          │  │    - Speak: "I think..."        │  │        │
│          │  └──────────────┬──────────────────┘  │        │
│          │                 │                     │        │
│          │  ┌──────────────▼──────────────────┐  │        │
│          │  │ 2. ACTION 🛠️                     │  │        │
│          │  │    - Execute selected tool      │  │        │
│          │  │    - get_weather()              │  │        │
│          │  │    - run_command()              │  │        │
│          │  └──────────────┬──────────────────┘  │        │
│          │                 │                     │        │
│          │  ┌──────────────▼──────────────────┐  │        │
│          │  │ 3. OBSERVE 👁️                   │  │        │
│          │  │    - Receive tool output        │  │        │
│          │  │    - Re-feed to LLM             │  │        │
│          │  └──────────────┬──────────────────┘  │        │
│          │                 │                     │        │
│          │  ┌──────────────▼──────────────────┐  │        │
│          │  │ 4. OUTPUT 🤖                    │  │        │
│          │  │    - Formulate response         │  │        │
│          │  │    - Speak answer               │  │        │
│          │  │    - Display in UI              │  │        │
│          │  └──────────────────────────────────┘  │        │
│          │                                         │        │
│          └─────────────────────────────────────────┘        │
│                         │                                    │
│          ┌──────────────▼──────────────────┐               │
│          │   OLLAMA LLM CLIENT              │               │
│          │   (HTTP Requests)                │               │
│          │                                  │               │
│          │  • Model: qwen3:1.7b            │               │
│          │  • JSON Format Output            │               │
│          │  • Streaming Support             │               │
│          │  • Local API: localhost:11434    │               │
│          └──────────────┬───────────────────┘               │
│                         │                                    │
└─────────────────────────┼────────────────────────────────────┘
                          │
                          │  JSON Request/Response
                          │
┌─────────────────────────▼────────────────────────────────────┐
│              OLLAMA SERVER (External Process)                │
├──────────────────────────────────────────────────────────────┤
│                                                               │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  Qwen3 1.7B Language Model                          │  │
│  │                                                      │  │
│  │  • LLM Processing                                   │  │
│  │  • JSON Output Generation                           │  │
│  │  • GPU/CPU Optimization                             │  │
│  │                                                      │  │
│  │  Process: ollama serve                              │  │
│  │  Port: 11434                                        │  │
│  │  URL: http://localhost:11434/api/chat               │  │
│  └──────────────────────────────────────────────────────┘  │
│                                                               │
└──────────────────────────────────────────────────────────────┘

┌──────────────────────────────────────────────────────────────┐
│                  EXTERNAL SERVICES LAYER                      │
├──────────────────────────────────────────────────────────────┤
│                                                               │
│  ┌───────────────────────────────────────────────────────┐  │
│  │ • wttr.in (Weather API)                               │  │
│  │ • Google Speech Recognition (Cloud)                   │  │
│  │ • System Commands (Local)                             │  │
│  └───────────────────────────────────────────────────────┘  │
│                                                               │
└──────────────────────────────────────────────────────────────┘
```

## Data Flow Diagram

```
User Input
    │
    ▼
┌────────────────┐
│ Microphone     │  ◄─── Record Audio (WAV/PCM)
└────────┬───────┘
         │
         ▼
┌────────────────────────┐
│ Speech Recognition     │  ◄─── Convert to Text
│ (Google API)           │
└────────┬───────────────┘
         │
         │ "What's weather in Paris?"
         │
         ▼
┌────────────────────────────────────────┐
│ VoiceWeatherAgent.process_query()      │
│                                        │
│ Messages = [System Prompt + Query]     │
└────────┬───────────────────────────────┘
         │
         ▼
┌────────────────────────────────────────┐
│ Call Ollama API                        │
│ POST /api/chat                         │
│ model: "qwen3:1.7b"                    │
│ format: "json"                         │
└────────┬───────────────────────────────┘
         │
         ▼
┌────────────────────────────────────────┐
│ Parse JSON Response                    │
│ {                                      │
│   "step": "plan",                      │
│   "content": "..."                     │
│ }                                      │
└────────┬───────────────────────────────┘
         │
         ├─ IF step == "plan"
         │  ├─ Print: "🧠 Plan: ..."
         │  ├─ Speak: "I think..."
         │  └─ Loop (continue)
         │
         ├─ IF step == "action"
         │  ├─ Extract tool name
         │  ├─ Extract tool input
         │  ├─ Execute tool
         │  │  └─ get_weather("Paris")
         │  │     ├─ API Call: wttr.in/Paris
         │  │     └─ Return: "15°C Sunny"
         │  ├─ Add observation to messages
         │  └─ Loop (continue)
         │
         └─ IF step == "output"
            ├─ Extract final response
            ├─ Display in UI
            ├─ Print: "🤖 Response: ..."
            ├─ Speak response
            └─ Return (break loop)

         ▼
┌────────────────────────────────────────┐
│ Text-to-Speech (pyttsx3)               │
│                                        │
│ "The weather in Paris is 15 degrees   │
│  Celsius and it's sunny today."        │
└────────┬───────────────────────────────┘
         │
         ▼
┌────────────────────────────────────────┐
│ Speaker Output                         │
│ Audio playback to user                 │
└────────────────────────────────────────┘
```

## Component Interaction Diagram

```
Streamlit UI                                Terminal App
    ▲ │                                         ▲ │
    │ │ User Input                              │ │ User Input
    │ ▼                                         │ ▼
┌─────────────────────────────────────────────────────────┐
│                                                          │
│  Voice Weather Agent Core (Shared Logic)                │
│                                                          │
│  ┌─────────────────────────────────────────────────┐   │
│  │ VoiceWeatherAgent Class                         │   │
│  │                                                  │   │
│  │ • __init__()           - Initialize             │   │
│  │ • get_weather()        - Tool 1                 │   │
│  │ • run_command()        - Tool 2                 │   │
│  │ • record_audio()       - Voice Input            │   │
│  │ • speak()              - Voice Output           │   │
│  │ • call_ollama()        - LLM API Call           │   │
│  │ • process_query()      - Agentic Loop           │   │
│  │                                                  │   │
│  └──────┬──────────────────────────────────────────┘   │
│         │                                               │
└─────────┼───────────────────────────────────────────────┘
          │
          ├─────────────────────────┬──────────────────┐
          │                         │                  │
          ▼                         ▼                  ▼
    ┌──────────────┐         ┌────────────────┐ ┌───────────┐
    │  Ollama      │         │  Weather API   │ │ System    │
    │  Server      │         │  (wttr.in)     │ │ Commands  │
    │ :11434       │         │                │ │           │
    └──────────────┘         └────────────────┘ └───────────┘
         (Local)                (Remote)         (Local)
```

## State Machine Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                   AGENT STATE MACHINE                        │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  START                                                      │
│    │                                                        │
│    ▼                                                        │
│  ┌──────────────┐                                          │
│  │  INIT AGENT  │                                          │
│  │              │                                          │
│  │ • Load Model │                                          │
│  │ • Load Tools │                                          │
│  └──────┬───────┘                                          │
│         │                                                  │
│         ▼                                                  │
│  ┌──────────────────┐                                      │
│  │  WAITING FOR     │  ◄────┐                             │
│  │  USER INPUT      │       │                             │
│  │                  │       │                             │
│  │ • Listen Mic     │       │                             │
│  │ • Wait for Text  │       │                             │
│  └──────┬───────────┘       │                             │
│         │                   │                             │
│         │ User Input        │                             │
│         ▼                   │                             │
│  ┌──────────────────┐       │                             │
│  │  PLANNING        │       │                             │
│  │  (step="plan")   │       │                             │
│  │                  │       │                             │
│  │ • Analyze Query  │       │                             │
│  │ • Select Tools   │       │                             │
│  │ • Speak Thought  │       │                             │
│  └──────┬───────────┘       │                             │
│         │                   │                             │
│         ├─────────────────────┤                            │
│         │                     │                            │
│         ▼                     ▼                            │
│  ┌─────────────┐      ┌──────────────┐                   │
│  │  ACTING     │      │  OUTPUTTING  │                   │
│  │ (step=      │      │ (step=       │                   │
│  │  "action")  │      │  "output")   │                   │
│  │             │      │              │                   │
│  │ • Execute   │      │ • Formulate  │                   │
│  │   Tool      │      │ • Speak      │                   │
│  │ • Observe   │      │ • Display    │                   │
│  │ • Continue  │      │ • Return     │                   │
│  │   Loop      │      │              │                   │
│  └──────┬──────┘      └──────┬───────┘                   │
│         │                    │                            │
│         │ More steps needed  │ Done                       │
│         │                    │                            │
│         └────────────────────┼────────┐                   │
│                              │        │                   │
│                              ▼        ▼                   │
│                        ┌────────────────────┐            │
│                        │ READY FOR NEXT     │            │
│                        │ USER INPUT         │            │
│                        └────────┬───────────┘            │
│                                 │                        │
│                                 └────────┬───────────┐   │
│                                          │           │   │
│                                    ┌─────▼──┐   ┌────▼──┐│
│                                    │ Continue│   │ Exit  ││
│                                    └─────┬──┘   └───────┘│
│                                          │               │
│                                          └──────┬────────┘
│                                                 │
│                                                 ▼
│                                              END
│
└─────────────────────────────────────────────────────────────┘
```

## Request/Response Cycle

```
┌─ COMPLETE USER QUERY CYCLE ─────────────────────────────┐
│                                                          │
│ 1. USER                                                 │
│    └─→ Speaks or Types: "What's weather in London?"     │
│                                                          │
│ 2. VOICE PROCESSING                                     │
│    └─→ Speech Recognition converts audio to text        │
│    └─→ Text: "What's weather in London?"                │
│                                                          │
│ 3. MESSAGE CONSTRUCTION                                 │
│    Messages = [                                         │
│      {"role": "system", "content": system_prompt},     │
│      {"role": "user", "content": "What's weather..."}  │
│    ]                                                    │
│                                                          │
│ 4. OLLAMA API CALL #1                                   │
│    POST http://localhost:11434/api/chat                │
│    {                                                    │
│      "model": "qwen3:1.7b",                            │
│      "messages": [...],                                 │
│      "format": "json",                                  │
│      "stream": false                                    │
│    }                                                    │
│                                                          │
│    Response: {                                          │
│      "message": {                                       │
│        "content": "{                                    │
│          \"step\": \"plan\",                            │
│          \"content\": \"The user wants weather...\"     │
│        }"                                               │
│      }                                                  │
│    }                                                    │
│                                                          │
│ 5. PARSE & STORE                                        │
│    ├─ Step: "plan"                                     │
│    ├─ Content: "The user wants weather..."             │
│    └─ Add to messages                                  │
│                                                          │
│ 6. DISPLAY & SPEAK                                      │
│    ├─ UI: 🧠 Plan: "The user wants weather..."        │
│    └─ Audio: Agent speaks thinking                     │
│                                                          │
│ 7. LOOP BACK TO OLLAMA (for action)                    │
│    Messages now contains plan response                  │
│                                                          │
│ 8. OLLAMA API CALL #2                                   │
│    Response: {"step": "action", "function": "get..."}  │
│                                                          │
│ 9. EXECUTE TOOL                                         │
│    get_weather("London")                                │
│    └─→ API Call: https://wttr.in/London?format=%C+%t  │
│    └─→ Result: "12°C Cloudy"                           │
│                                                          │
│ 10. OBSERVE & CONTINUE                                  │
│     Add observation to messages                         │
│                                                          │
│ 11. OLLAMA API CALL #3                                  │
│     Response: {"step": "output", "content": "..."}     │
│                                                          │
│ 12. FINAL RESPONSE                                      │
│     Content: "The weather in London is 12 degrees...   │
│                                                          │
│ 13. OUTPUT                                              │
│     ├─ UI: 🤖 Response: "The weather..."              │
│     ├─ Audio: Agent speaks answer                      │
│     └─ Return                                           │
│                                                          │
└──────────────────────────────────────────────────────────┘
```

---

This architecture ensures:
- ✅ Clean separation of concerns
- ✅ Extensible tool system
- ✅ Transparent agentic reasoning
- ✅ Multi-interface support
- ✅ Local processing (privacy-first)
- ✅ Robust error handling
