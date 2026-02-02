# 📚 API Documentation

Complete API reference for the Task Manager Application.

## Base URL
```
Local: http://localhost:5000/api
Production: https://your-app.com/api
```

## Authentication

All protected endpoints require a JWT token in the Authorization header:
```
Authorization: Bearer <your_jwt_token>
```

---

## Authentication Endpoints

### Register User

Create a new user account.

**Endpoint:** `POST /auth/register`

**Access:** Public

**Request Body:**
```json
{
  "username": "john_doe",
  "email": "john@example.com",
  "password": "password123"
}
```

**Validation Rules:**
- `username`: 3-30 characters, required
- `email`: Valid email format, required
- `password`: Minimum 6 characters, required

**Success Response (201):**
```json
{
  "message": "User registered successfully",
  "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "user": {
    "id": "507f1f77bcf86cd799439011",
    "username": "john_doe",
    "email": "john@example.com"
  }
}
```

**Error Responses:**
- `400`: Validation errors or user already exists
- `500`: Server error

---

### Login User

Authenticate existing user.

**Endpoint:** `POST /auth/login`

**Access:** Public

**Request Body:**
```json
{
  "email": "john@example.com",
  "password": "password123"
}
```

**Success Response (200):**
```json
{
  "message": "Login successful",
  "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "user": {
    "id": "507f1f77bcf86cd799439011",
    "username": "john_doe",
    "email": "john@example.com"
  }
}
```

**Error Responses:**
- `400`: Validation errors
- `401`: Invalid credentials
- `500`: Server error

---

### Get Current User

Get authenticated user's information.

**Endpoint:** `GET /auth/me`

**Access:** Protected

**Headers:**
```
Authorization: Bearer <token>
```

**Success Response (200):**
```json
{
  "user": {
    "id": "507f1f77bcf86cd799439011",
    "username": "john_doe",
    "email": "john@example.com",
    "createdAt": "2024-01-15T10:30:00.000Z"
  }
}
```

**Error Responses:**
- `401`: Unauthorized (invalid/missing token)
- `500`: Server error

---

## Task Endpoints

### Get All Tasks

Retrieve all tasks for the authenticated user with optional filtering and sorting.

**Endpoint:** `GET /tasks`

**Access:** Protected

**Query Parameters:**
| Parameter | Type | Description | Example |
|-----------|------|-------------|---------|
| status | string | Filter by status | `?status=pending` |
| priority | string | Filter by priority | `?priority=high` |
| search | string | Search in title/description | `?search=meeting` |
| sortBy | string | Field to sort by | `?sortBy=dueDate` |
| order | string | Sort order (asc/desc) | `?order=desc` |

**Valid Values:**
- `status`: pending, in-progress, completed
- `priority`: low, medium, high
- `sortBy`: createdAt, dueDate, priority, title

**Example Request:**
```
GET /tasks?status=pending&priority=high&sortBy=dueDate&order=asc
```

**Success Response (200):**
```json
{
  "count": 2,
  "tasks": [
    {
      "_id": "507f1f77bcf86cd799439011",
      "title": "Complete project documentation",
      "description": "Write comprehensive API docs",
      "status": "in-progress",
      "priority": "high",
      "dueDate": "2024-12-31T00:00:00.000Z",
      "tags": ["documentation", "urgent"],
      "user": "507f191e810c19729de860ea",
      "completed": false,
      "completedAt": null,
      "createdAt": "2024-01-15T10:30:00.000Z",
      "updatedAt": "2024-01-16T14:20:00.000Z"
    }
  ]
}
```

**Error Responses:**
- `401`: Unauthorized
- `500`: Server error

---

### Get Single Task

Retrieve a specific task by ID.

**Endpoint:** `GET /tasks/:id`

**Access:** Protected

**URL Parameters:**
- `id`: Task ID (MongoDB ObjectId)

**Success Response (200):**
```json
{
  "_id": "507f1f77bcf86cd799439011",
  "title": "Complete project documentation",
  "description": "Write comprehensive API docs",
  "status": "in-progress",
  "priority": "high",
  "dueDate": "2024-12-31T00:00:00.000Z",
  "tags": ["documentation", "urgent"],
  "user": "507f191e810c19729de860ea",
  "completed": false,
  "completedAt": null,
  "createdAt": "2024-01-15T10:30:00.000Z",
  "updatedAt": "2024-01-16T14:20:00.000Z"
}
```

**Error Responses:**
- `401`: Unauthorized
- `404`: Task not found
- `500`: Server error

---

### Create Task

Create a new task.

**Endpoint:** `POST /tasks`

**Access:** Protected

**Request Body:**
```json
{
  "title": "Complete project documentation",
  "description": "Write comprehensive API docs",
  "status": "pending",
  "priority": "high",
  "dueDate": "2024-12-31",
  "tags": ["documentation", "urgent"]
}
```

**Validation Rules:**
- `title`: Required, max 100 characters
- `description`: Optional, max 500 characters
- `status`: Optional, one of: pending, in-progress, completed
- `priority`: Optional, one of: low, medium, high
- `dueDate`: Optional, ISO8601 date format
- `tags`: Optional, array of strings

**Success Response (201):**
```json
{
  "message": "Task created successfully",
  "task": {
    "_id": "507f1f77bcf86cd799439011",
    "title": "Complete project documentation",
    "description": "Write comprehensive API docs",
    "status": "pending",
    "priority": "high",
    "dueDate": "2024-12-31T00:00:00.000Z",
    "tags": ["documentation", "urgent"],
    "user": "507f191e810c19729de860ea",
    "completed": false,
    "completedAt": null,
    "createdAt": "2024-01-15T10:30:00.000Z",
    "updatedAt": "2024-01-15T10:30:00.000Z"
  }
}
```

**Error Responses:**
- `400`: Validation errors
- `401`: Unauthorized
- `500`: Server error

---

### Update Task

Update an existing task.

**Endpoint:** `PUT /tasks/:id`

**Access:** Protected

**URL Parameters:**
- `id`: Task ID

**Request Body:**
```json
{
  "title": "Updated title",
  "status": "completed",
  "priority": "medium"
}
```

**Note:** Only include fields you want to update. All fields are optional.

**Success Response (200):**
```json
{
  "message": "Task updated successfully",
  "task": {
    "_id": "507f1f77bcf86cd799439011",
    "title": "Updated title",
    "description": "Write comprehensive API docs",
    "status": "completed",
    "priority": "medium",
    "dueDate": "2024-12-31T00:00:00.000Z",
    "tags": ["documentation", "urgent"],
    "user": "507f191e810c19729de860ea",
    "completed": true,
    "completedAt": "2024-01-16T15:30:00.000Z",
    "createdAt": "2024-01-15T10:30:00.000Z",
    "updatedAt": "2024-01-16T15:30:00.000Z"
  }
}
```

**Error Responses:**
- `400`: Validation errors
- `401`: Unauthorized
- `404`: Task not found
- `500`: Server error

---

### Delete Task

Delete a task permanently.

**Endpoint:** `DELETE /tasks/:id`

**Access:** Protected

**URL Parameters:**
- `id`: Task ID

**Success Response (200):**
```json
{
  "message": "Task deleted successfully"
}
```

**Error Responses:**
- `401`: Unauthorized
- `404`: Task not found
- `500`: Server error

---

### Get Task Statistics

Get overview statistics of user's tasks.

**Endpoint:** `GET /tasks/stats/overview`

**Access:** Protected

**Success Response (200):**
```json
{
  "total": 25,
  "pending": 8,
  "inProgress": 12,
  "completed": 5,
  "high": 6,
  "medium": 14,
  "low": 5
}
```

**Error Responses:**
- `401`: Unauthorized
- `500`: Server error

---

## Error Response Format

All errors follow this format:

```json
{
  "message": "Error description"
}
```

Or for validation errors:

```json
{
  "errors": [
    {
      "msg": "Username must be 3-30 characters",
      "param": "username",
      "location": "body"
    }
  ]
}
```

---

## HTTP Status Codes

| Code | Meaning |
|------|---------|
| 200 | OK - Request succeeded |
| 201 | Created - Resource created successfully |
| 400 | Bad Request - Invalid input/validation error |
| 401 | Unauthorized - Missing or invalid token |
| 404 | Not Found - Resource doesn't exist |
| 500 | Internal Server Error - Server-side error |

---

## Rate Limiting

Currently no rate limiting is implemented. Consider implementing rate limiting in production:

```javascript
const rateLimit = require('express-rate-limit');

const limiter = rateLimit({
  windowMs: 15 * 60 * 1000, // 15 minutes
  max: 100 // limit each IP to 100 requests per windowMs
});

app.use('/api/', limiter);
```

---

## CORS Configuration

The API accepts requests from any origin in development. In production, configure CORS properly:

```javascript
const corsOptions = {
  origin: process.env.FRONTEND_URL,
  credentials: true
};
app.use(cors(corsOptions));
```

---

## Example Usage with cURL

### Register
```bash
curl -X POST http://localhost:5000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "username": "john_doe",
    "email": "john@example.com",
    "password": "password123"
  }'
```

### Login
```bash
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "john@example.com",
    "password": "password123"
  }'
```

### Get Tasks
```bash
curl -X GET http://localhost:5000/api/tasks \
  -H "Authorization: Bearer YOUR_TOKEN_HERE"
```

### Create Task
```bash
curl -X POST http://localhost:5000/api/tasks \
  -H "Authorization: Bearer YOUR_TOKEN_HERE" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "New Task",
    "description": "Task description",
    "priority": "high"
  }'
```

---

## Testing with Postman

1. Import the API endpoints into Postman
2. Create an environment with:
   - `baseUrl`: http://localhost:5000/api
   - `token`: (will be set after login)
3. After login, save the token to environment variable
4. Use `{{token}}` in Authorization header for protected routes

---

## Webhooks (Future Enhancement)

Consider adding webhooks for task events:
- Task created
- Task updated
- Task completed
- Task deleted

---

## Version History

### v1.0.0 (Current)
- User authentication
- Task CRUD operations
- Filtering and sorting
- Task statistics

### Future Versions
- v1.1.0: File attachments
- v1.2.0: Task sharing
- v1.3.0: Real-time updates
- v2.0.0: Teams and collaboration

---

## Support

For API issues or questions:
- GitHub Issues: https://github.com/yourusername/task-manager-app/issues
- Email: your.email@example.com
- Documentation: https://github.com/yourusername/task-manager-app

---

Last Updated: January 2024
