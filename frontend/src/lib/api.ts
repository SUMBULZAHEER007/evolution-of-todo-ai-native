// src/lib/api.ts
const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000/api/v1';

export interface Todo {
  id: number;
  title: string;
  description?: string;
  is_completed: boolean;
  created_at: string;
  updated_at: string;
}

export interface CreateTodoRequest {
  title: string;
  description?: string;
  is_completed?: boolean;
}

export interface UpdateTodoRequest {
  title?: string;
  description?: string;
  is_completed?: boolean;
}

class ApiService {
  private baseUrl: string;

  constructor(baseUrl: string) {
    this.baseUrl = baseUrl;
  }

  // Helper method to handle API responses
  private async handleResponse<T>(response: Response): Promise<T> {
    if (!response.ok) {
      const errorData = await response.json().catch(() => ({}));
      throw new Error(errorData.detail || `HTTP error! status: ${response.status}`);
    }
    return response.json();
  }

  // Get all todos
  async getTodos(): Promise<Todo[]> {
    const response = await fetch(`${this.baseUrl}/todos/`);
    return this.handleResponse<Todo[]>(response);
  }

  // Create a new todo
  async createTodo(todo: CreateTodoRequest): Promise<Todo> {
    const response = await fetch(`${this.baseUrl}/todos/`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(todo),
    });
    return this.handleResponse<Todo>(response);
  }

  // Update a todo
  async updateTodo(id: number, todo: UpdateTodoRequest): Promise<Todo> {
    const response = await fetch(`${this.baseUrl}/todos/${id}`, {
      method: 'PUT',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(todo),
    });
    return this.handleResponse<Todo>(response);
  }

  // Delete a todo
  async deleteTodo(id: number): Promise<{ message: string }> {
    const response = await fetch(`${this.baseUrl}/todos/${id}`, {
      method: 'DELETE',
    });
    return this.handleResponse<{ message: string }>(response);
  }
}

// Create a singleton instance
export const apiService = new ApiService(API_BASE_URL);

// Export individual functions for convenience
export const { getTodos, createTodo, updateTodo, deleteTodo } = apiService;