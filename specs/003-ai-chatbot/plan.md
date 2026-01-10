# Phase 3 Technical Plan – AI-Powered Todo Chatbot

## Architecture Overview
- Integration of an AI agent into the existing FastAPI backend
- Use of LangGraph for creating the conversational AI agent
- Implementation of tools that allow the AI to interact with the todo service
- Support for both English and Urdu language processing
- New API endpoints for chatbot interaction
- Frontend integration with a chat interface

## AI Agent Architecture
```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Frontend      │───▶│   FastAPI        │───▶│   AI Agent      │
│   Chat UI       │    │   Backend        │    │   (LangGraph)   │
└─────────────────┘    └──────────────────┘    └─────────────────┘
                                │                         │
                                ▼                         ▼
                       ┌──────────────────┐    ┌─────────────────┐
                       │   Todo Service   │◀───│   Tools         │
                       │   (SQLModel)     │    │   (CRUD Ops)    │
                       └──────────────────┘    └─────────────────┘
```

## Components

### 1. AI Agent Service
- **Location**: `backend/app/ai_agent/`
- **Framework**: LangGraph for creating the conversational agent
- **Responsibilities**:
  - Process natural language inputs
  - Determine appropriate actions based on user intent
  - Call tools to interact with the todo service
  - Maintain conversation state and context
  - Handle multi-language support (English/Urdu)

### 2. AI Tools
- **Location**: `backend/app/ai_agent/tools.py`
- **Purpose**: Functions that the AI agent can call to perform todo operations
- **Tools**:
  - `create_todo_tool`: Creates a new todo based on natural language input
  - `get_todos_tool`: Retrieves all todos
  - `update_todo_tool`: Updates a specific todo (e.g., mark as complete)
  - `delete_todo_tool`: Deletes a specific todo
  - `language_detection_tool`: Detects input language (English/Urdu)

### 3. API Endpoints
- **Location**: `backend/app/api/routes/chat.py`
- **Endpoints**:
  - `POST /api/v1/chat/` - Process a chat message and return AI response
  - `POST /api/v1/chat/start/` - Initialize a new chat session
  - `GET /api/v1/chat/{session_id}/history` - Retrieve chat history

### 4. Frontend Chat Interface
- **Location**: `frontend/src/components/ChatInterface.tsx`
- **Features**:
  - Real-time chat interface
  - Message history display
  - Input field with send button
  - Loading indicators during AI processing
  - Support for both English and Urdu text

## Implementation Flow

### 1. User sends message
- Frontend sends user message to `/api/v1/chat/`
- Request includes session ID and message text

### 2. Backend processes message
- FastAPI endpoint receives the message
- Message is passed to the AI agent
- AI agent determines intent and calls appropriate tools

### 3. AI agent executes tools
- AI agent calls tools to interact with todo service
- Tools perform CRUD operations on the database
- Results are returned to the AI agent

### 4. AI generates response
- AI agent formulates a natural language response
- Response is returned to the frontend
- Frontend displays the response in the chat interface

## Data Models

### Chat Session
```python
class ChatSession(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    session_id: str
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
```

### Chat Message
```python
class ChatMessage(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    session_id: str
    role: str  # "user" or "assistant"
    content: str
    timestamp: datetime = Field(default_factory=datetime.now)
    language: str  # "en" or "ur"
```

## AI Tools Implementation

### Create Todo Tool
- Parses natural language to extract task title and description
- Examples: "Add a task to buy groceries" → title: "buy groceries"
- Calls the existing todo service to create the task

### Get Todos Tool
- Retrieves all todos from the service
- Formats the response for the AI agent
- Handles cases where no todos exist

### Update Todo Tool
- Identifies which todo to update based on user input
- Parses natural language to determine update action (e.g., mark complete)
- Examples: "Mark task #3 as done" → update todo with id=3, is_completed=True

### Delete Todo Tool
- Identifies which todo to delete based on user input
- Examples: "Delete the meeting reminder" → find and delete matching todo

## Language Support

### Language Detection
- Use language detection libraries to identify input language
- Default to English if detection fails
- Store language preference per session

### Multi-language Processing
- Implement language-specific processing for better understanding
- Provide responses in the same language as input
- Handle code-switching (mixing English and Urdu in one sentence)

## Security Considerations
- Validate and sanitize all user inputs before processing
- Implement rate limiting for chat endpoints
- Secure session management
- Protect against prompt injection attacks

## Error Handling
- Graceful handling of AI service failures
- Fallback responses when AI cannot understand input
- Clear error messages to users
- Logging for debugging AI interactions

## Testing Strategy
- Unit tests for individual AI tools
- Integration tests for AI agent workflows
- End-to-end tests for chat functionality
- Language-specific tests for multi-language support

## Deployment Considerations
- AI model loading and initialization
- Resource requirements for AI processing
- Caching strategies for improved performance
- Monitoring and logging for AI interactions