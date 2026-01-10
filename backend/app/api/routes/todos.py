from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from typing import List
from app.models.todo import Todo, TodoCreate, TodoUpdate, TodoResponse
from app.database.session import get_session
from datetime import datetime

router = APIRouter()


@router.post("/todos/", response_model=TodoResponse, status_code=201)
async def create_todo(todo: TodoCreate, session: Session = Depends(get_session)) -> TodoResponse:
    """Create a new todo item."""
    db_todo = Todo.model_validate(todo.model_dump())
    session.add(db_todo)
    session.commit()
    session.refresh(db_todo)
    return TodoResponse.model_validate(db_todo)


@router.get("/todos/", response_model=List[TodoResponse])
async def read_todos(
    skip: int = 0,
    limit: int = 100,
    session: Session = Depends(get_session)
) -> List[TodoResponse]:
    """Retrieve all todo items."""
    statement = select(Todo).offset(skip).limit(limit)
    results = session.exec(statement)
    todos = results.all()
    return [TodoResponse.model_validate(todo) for todo in todos]


@router.get("/todos/{todo_id}", response_model=TodoResponse)
async def read_todo(todo_id: int, session: Session = Depends(get_session)) -> TodoResponse:
    """Retrieve a specific todo item by ID."""
    statement = select(Todo).where(Todo.id == todo_id)
    todo = session.exec(statement).first()
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    return TodoResponse.model_validate(todo)


@router.put("/todos/{todo_id}", response_model=TodoResponse)
async def update_todo(
    todo_id: int,
    todo_update: TodoUpdate,
    session: Session = Depends(get_session)
) -> TodoResponse:
    """Update a specific todo item by ID."""
    statement = select(Todo).where(Todo.id == todo_id)
    db_todo = session.exec(statement).first()
    if not db_todo:
        raise HTTPException(status_code=404, detail="Todo not found")

    # Update fields that were provided
    update_data = todo_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_todo, field, value)

    # Update the updated_at timestamp
    db_todo.updated_at = datetime.now()

    session.add(db_todo)
    session.commit()
    session.refresh(db_todo)
    return TodoResponse.model_validate(db_todo)


@router.delete("/todos/{todo_id}")
async def delete_todo(todo_id: int, session: Session = Depends(get_session)) -> dict:
    """Delete a specific todo item by ID."""
    statement = select(Todo).where(Todo.id == todo_id)
    todo = session.exec(statement).first()
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")

    session.delete(todo)
    session.commit()
    return {"message": "Todo deleted successfully"}