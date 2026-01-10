"""
AI Agent Service for the Todo application using LangGraph.

This module implements an AI agent that can understand natural language
commands to manage todos. It uses LangGraph to create a conversational
agent that can call tools to interact with the todo service.
"""

from typing import Dict, List, Optional, Literal
from langchain_core.tools import tool
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage
from langgraph.graph import StateGraph, START, END
from langgraph.prebuilt import ToolExecutor, ToolInvocation
from app.models.todo import TodoCreate, TodoUpdate
from app.services.todo_service import TodoService
from sqlmodel import Session
from app.database.session import get_session


# Define the state structure
class AgentState:
    messages: List[BaseMessage]
    user_input: str
    detected_language: str
    session_id: str
    next_action: str


# Tool definitions
@tool
def create_todo_tool(title: str, description: Optional[str] = None) -> Dict:
    """
    Creates a new todo item.

    Args:
        title: The title of the todo
        description: Optional description of the todo

    Returns:
        A dictionary with the result of the operation
    """
    # Get a session and create the service
    with next(get_session()) as session:
        todo_service = TodoService(session)
        todo_create = TodoCreate(title=title, description=description)
        new_todo = todo_service.create_todo(todo_create)
        return {
            "status": "success",
            "message": f"Created todo: {new_todo.title}",
            "todo_id": new_todo.id
        }


@tool
def get_todos_tool() -> List[Dict]:
    """
    Retrieves all todo items.

    Returns:
        A list of todo dictionaries
    """
    with next(get_session()) as session:
        todo_service = TodoService(session)
        todos = todo_service.get_todos()
        return [
            {
                "id": todo.id,
                "title": todo.title,
                "description": todo.description,
                "is_completed": todo.is_completed,
                "created_at": todo.created_at.isoformat() if todo.created_at else None
            }
            for todo in todos
        ]


@tool
def update_todo_tool(todo_id: int, title: Optional[str] = None, description: Optional[str] = None, is_completed: Optional[bool] = None) -> Dict:
    """
    Updates an existing todo item.

    Args:
        todo_id: The ID of the todo to update
        title: New title (optional)
        description: New description (optional)
        is_completed: New completion status (optional)

    Returns:
        A dictionary with the result of the operation
    """
    with next(get_session()) as session:
        todo_service = TodoService(session)
        update_data = TodoUpdate(
            title=title if title is not None else ...,
            description=description if description is not None else ...,
            is_completed=is_completed if is_completed is not None else ...
        )
        # Handle ellipsis in update
        update_dict = update_data.model_dump()
        # Remove keys with ellipsis values
        update_dict = {k: v for k, v in update_dict.items() if v is not ...}
        update_data = TodoUpdate(**update_dict)

        updated_todo = todo_service.update_todo(todo_id, update_data)
        if updated_todo:
            return {
                "status": "success",
                "message": f"Updated todo: {updated_todo.title}",
                "todo_id": updated_todo.id
            }
        else:
            return {
                "status": "error",
                "message": f"Todo with ID {todo_id} not found"
            }


@tool
def delete_todo_tool(todo_id: int) -> Dict:
    """
    Deletes a todo item.

    Args:
        todo_id: The ID of the todo to delete

    Returns:
        A dictionary with the result of the operation
    """
    with next(get_session()) as session:
        todo_service = TodoService(session)
        success = todo_service.delete_todo(todo_id)
        if success:
            return {
                "status": "success",
                "message": f"Deleted todo with ID: {todo_id}"
            }
        else:
            return {
                "status": "error",
                "message": f"Todo with ID {todo_id} not found"
            }


@tool
def detect_language_tool(text: str) -> str:
    """
    Detects the language of the input text.

    Args:
        text: The text to analyze

    Returns:
        The detected language code ('en' for English, 'ur' for Urdu, 'unknown' otherwise)
    """
    # Simple heuristic for Urdu detection (Urdu uses Arabic script)
    # In a real implementation, you would use a proper language detection library
    urdu_chars = set('\u0600-\u06FF')  # Arabic/Persian/Urdu Unicode block
    urdu_count = sum(1 for char in text if char in urdu_chars)

    if urdu_count > len(text) * 0.3:  # If more than 30% are Urdu characters
        return 'ur'
    else:
        return 'en'


# Define tools list
tools = [create_todo_tool, get_todos_tool, update_todo_tool, delete_todo_tool, detect_language_tool]
tool_executor = ToolExecutor(tools=tools)


# Define the function that determines whether to continue or not
def should_continue(state: AgentState) -> Literal["tools", "__end__"]:
    messages = state["messages"]
    last_message = messages[-1]
    # If the LLM makes a tool call, then we continue
    if last_message.tool_calls:
        return "tools"
    # Otherwise, we stop (reply to the user)
    else:
        return "__end__"


# Define the function that calls the model
def call_model(state: AgentState):
    # Define the prompt
    prompt = ChatPromptTemplate.from_messages([
        ("system", """You are a helpful assistant that manages a todo list.
        You can create, read, update, and delete todos based on user requests.
        Respond in the same language the user used (English or Urdu).
        Use the available tools to perform operations on the todo list.
        When a user asks to mark a task as complete, use the update_todo_tool with is_completed=True.
        When a user asks to mark a task as incomplete, use the update_todo_tool with is_completed=False.
        When a user asks to delete a task, use the delete_todo_tool.
        When a user asks to see their tasks, use the get_todos_tool.
        When a user asks to add a task, use the create_todo_tool.
        When a user asks to update a task, use the update_todo_tool.
        Always be helpful and confirm actions to the user."""),
        MessagesPlaceholder(variable_name="messages"),
    ])

    # Bind the tools to the LLM
    llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0)
    llm_with_tools = llm.bind_tools(tools)

    # Construct the chain
    chain = prompt | llm_with_tools

    # Get the response
    response = chain.invoke({"messages": state["messages"]})

    # Add the response to the state
    return {"messages": [response]}


# Define the function to execute tools
def call_tool(state: AgentState):
    # We identify the last message as the one with the tool call
    last_message = state["messages"][-1]
    # `tool_calls` is an attribute that `BaseMessage` has
    tool_call = last_message.tool_calls[0]

    # Execute the tool call
    action = ToolInvocation(
        tool=tool_call["name"],
        tool_input=tool_call["args"]
    )

    # Execute the tool
    response = tool_executor.invoke(action)

    # Convert the response to an AI message
    return {"messages": [AIMessage(content=str(response))]}


def create_todo_agent():
    """
    Creates and compiles the LangGraph agent for todo management.

    Returns:
        The compiled LangGraph agent
    """
    # Define a new graph
    workflow = StateGraph(AgentState)

    # Define the nodes we will cycle between
    workflow.add_node("agent", call_model)
    workflow.add_node("tools", call_tool)

    # Set the entrypoint as `agent`
    # This means that this node is the first one called
    workflow.add_edge(START, "agent")

    # We now add a conditional edge
    workflow.add_conditional_edges(
        # First, we define the start node. We use `agent`.
        # This means these are the edges taken after the `agent` node is called.
        "agent",
        # Next, we pass in the function that will determine which node is called next.
        should_continue,
        # Finally we pass in a mapping.
        # The keys are strings, and the values are other nodes.
        # END is a special node marking that the graph should finish.
        # What will happen is we will call `should_continue`, and then the output of that
        # will be matched against the keys in this mapping.
        # Based on which one it matches, that node will then be called.
        {
            # If `tools`, then we call the tool node.
            "tools": "tools",
            # Otherwise we finish.
            "__end__": END
        }
    )

    # We now add a normal edge from `tools` to `agent`.
    # This means that after `tools` is called, `agent` node is called next.
    workflow.add_edge("tools", "agent")

    # Finally, we compile it!
    # This compiles it into a LangChain Runnable,
    # meaning you can use it as you would any other runnable
    app = workflow.compile()
    return app


# Initialize the agent
todo_agent = create_todo_agent()


def process_user_message(user_message: str, session_id: str = "default") -> str:
    """
    Process a user message through the AI agent.

    Args:
        user_message: The message from the user
        session_id: The session identifier

    Returns:
        The AI's response to the user
    """
    # Detect language
    language = detect_language_tool(user_message)

    # Create initial state
    initial_state = {
        "messages": [HumanMessage(content=user_message)],
        "user_input": user_message,
        "detected_language": language,
        "session_id": session_id,
        "next_action": ""
    }

    # Run the agent
    result = todo_agent.invoke(initial_state)

    # Extract the final response
    final_message = result["messages"][-1]
    return final_message.content