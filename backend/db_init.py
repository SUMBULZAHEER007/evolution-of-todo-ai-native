#!/usr/bin/env python3
"""
Database initialization script for the Todo application.
This script ensures the database tables are created in Neon PostgreSQL.
"""

import asyncio
from sqlmodel import SQLModel
from app.database.session import engine
from app.models.todo import Todo


async def create_tables():
    """Create database tables."""
    print("Creating database tables...")
    SQLModel.metadata.create_all(bind=engine)
    print("Tables created successfully!")


async def test_connection():
    """Test the database connection by creating a sample todo."""
    from sqlmodel import Session, select
    
    print("Testing database connection...")
    
    with Session(engine) as session:
        # Create a test todo
        test_todo = Todo(
            title="Test connection",
            description="This is a test todo to verify the database connection",
            is_completed=False
        )
        
        session.add(test_todo)
        session.commit()
        session.refresh(test_todo)
        
        print(f"Created test todo with ID: {test_todo.id}")
        
        # Verify it was created
        statement = select(Todo).where(Todo.id == test_todo.id)
        result = session.exec(statement).first()
        
        if result:
            print(f"Verified: Todo exists in database with title: {result.title}")
        else:
            print("Error: Todo was not found in database")
    
    return test_todo.id


async def main():
    """Main function to run database initialization."""
    try:
        await create_tables()
        todo_id = await test_connection()
        
        print("\nDatabase setup completed successfully!")
        print(f"Test todo created with ID: {todo_id}")
        
        # Clean up the test todo
        from sqlmodel import Session, delete
        with Session(engine) as session:
            statement = delete(Todo).where(Todo.id == todo_id)
            session.exec(statement)
            session.commit()
            print("Test todo cleaned up.")
        
    except Exception as e:
        print(f"Error during database setup: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    asyncio.run(main())