# Day 13 – Building an AI Agent with n8n

## Objective

Build an AI-powered StudyBuddy agent using n8n
that can dynamically select tools, maintain
conversation context, and provide beginner-friendly
educational responses.

## Concepts Learned

- AI agents and autonomous tool selection
- Fixed workflows vs AI agents
- Chat models and system instructions
- Conversation memory
- Tool calling
- Dynamic API parameters using $fromAI()
- Execution monitoring and debugging

## Tech Stack

- n8n Cloud
- Groq API
- Qwen (qwen/qwen3.8-27b)
- Simple Memory
- Calculator Tool
- Wikipedia MediaWiki API

## Workflow Architecture

```text
Chat Trigger
    |
    v
AI Agent
    |-- Groq Chat Model
    |-- Simple Memory
    |-- Calculator
    |-- HTTP Request (Wikipedia API)
    |
    v
AI Response
```

## Implementation

### 1. Chat Trigger

Receives user messages and initiates the agent
workflow.

### 2. AI Agent

Uses system instructions to select appropriate
tools, maintain context, generate concise
explanations, and ask check-your-understanding
questions.

### 3. Groq Chat Model

- Model: qwen/qwen3.8-27b
- Temperature: 0.2
- Maximum tokens: 1024

### 4. Simple Memory

Maintains conversation context across messages
in the same chat session.

### 5. Calculator Tool

Performs arithmetic calculations instead of
relying on the language model's calculations.

### 6. Wikipedia API Tool

The built-in Wikipedia tool encountered a network
response error. It was replaced with an HTTP
Request tool connected to the MediaWiki Action API.

Endpoint:
https://en.wikipedia.org/w/api.php

Dynamic article title:

```javascript
{{ $fromAI('topic', 'Exact Wikipedia article title relevant to the user question', 'string') }}
```

The API retrieves article introductions in plain
text using dynamically selected article titles.

## Testing and Results

| Test | Result | Status |
|---|---|---|
| Conversational response | Explained attention mechanisms | Passed |
| Factual question | Identified Transformer paper and year | Passed |
| Arithmetic | 512 × 512 = 262,144 | Passed |
| Conversation memory | Recalled attention mechanisms | Passed |
| Calculator execution | Tool execution verified after prompt refinement | Passed |
| Wikipedia API | Retrieved Transformer article extract | Passed |

## Challenges and Solutions

- The agent initially answered questions without
  calling tools. Refined system instructions and
  explicitly requested tool usage during retesting.

- The built-in Wikipedia tool returned a network
  error. Replaced it with the MediaWiki API through
  an HTTP Request tool.

- The $fromAI() expression displayed undefined
  in the editor preview but resolved successfully
  during agent execution.

## Fixed Workflow vs AI Agent

A fixed workflow follows predefined execution
steps, whereas an AI agent dynamically decides
which tools to use based on the user's request.

## Key Takeaways

- Correct answers alone do not prove tool execution.
- Execution logs help verify actual tool usage.
- AI agents can integrate external APIs as tools.
- Conversation memory enables context-aware
  interactions.
- Prompt refinement improves tool selection, but
  does not guarantee it for every input.

## Workflow File

`n8n/day13-studybuddy-agent.json`

## Status

Day 13 implementation and functional testing
completed.