# 📋 Task Manager Application

A full-stack task management application built with the MERN stack (MongoDB, Express.js, React, Node.js). Manage your tasks efficiently with features like authentication, filtering, sorting, and real-time statistics.

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Node](https://img.shields.io/badge/node-%3E%3D14.0.0-brightgreen)
![React](https://img.shields.io/badge/react-18.2.0-blue)

## ✨ Features

- 🔐 **User Authentication** - Secure registration and login with JWT
- ✅ **Task Management** - Create, read, update, and delete tasks
- 🏷️ **Task Properties** - Title, description, status, priority, due date, and tags
- 🔍 **Advanced Filtering** - Search and filter by status, priority, and more
- 📊 **Statistics Dashboard** - Real-time overview of task statistics
- 📱 **Responsive Design** - Works seamlessly on desktop and mobile
- 🎨 **Modern UI** - Clean and intuitive user interface

## 🛠️ Tech Stack

### Backend
- **Node.js** - JavaScript runtime
- **Express.js** - Web application framework
- **MongoDB** - NoSQL database
- **Mongoose** - MongoDB object modeling
- **JWT** - JSON Web Tokens for authentication
- **bcryptjs** - Password hashing

### Frontend
- **React** - UI library
- **React Router** - Client-side routing
- **Axios** - HTTP client
- **React Toastify** - Toast notifications
- **React Icons** - Icon library
- **Vite** - Build tool and dev server

## 📦 Installation

### Prerequisites
- Node.js (v14 or higher)
- MongoDB (local or Atlas)
- npm or yarn

### 1. Clone the repository
```bash
git clone https://github.com/yourusername/task-manager-app.git
cd task-manager-app
```

### 2. Backend Setup
```bash
# Install backend dependencies
npm install

# Create .env file
cp .env.example .env

# Update .env with your configuration
# PORT=5000
# MONGODB_URI=mongodb://localhost:27017/taskmanager
# JWT_SECRET=your_secret_key
# NODE_ENV=development
```

### 3. Frontend Setup
```bash
# Navigate to client directory
cd client

# Install frontend dependencies
npm install
```

### 4. Database Setup
Make sure MongoDB is running on your system:
```bash
# For local MongoDB
mongod

# Or use MongoDB Atlas (cloud)
# Update MONGODB_URI in .env with your Atlas connection string
```

## 🚀 Running the Application

### Development Mode

#### Start Backend Server (Terminal 1)
```bash
# From project root
npm run dev
```
Backend will run on http://localhost:5000

#### Start Frontend Development Server (Terminal 2)
```bash
# From project root
cd client
npm run dev
```
Frontend will run on http://localhost:3000

### Production Build

#### Build Frontend
```bash
cd client
npm run build
```

#### Start Production Server
```bash
npm start
```

## 📁 Project Structure

```
task-manager-app/
├── client/                  # React frontend
│   ├── public/
│   ├── src/
│   │   ├── components/      # Reusable components
│   │   │   ├── Navbar.jsx
│   │   │   ├── Navbar.css
│   │   │   └── TaskModal.jsx
│   │   ├── context/         # React context
│   │   │   └── AuthContext.jsx
│   │   ├── pages/           # Page components
│   │   │   ├── Login.jsx
│   │   │   ├── Register.jsx
│   │   │   └── Dashboard.jsx
│   │   ├── services/        # API services
│   │   │   └── api.js
│   │   ├── App.jsx          # Main app component
│   │   ├── App.css
│   │   ├── main.jsx         # Entry point
│   │   └── index.css        # Global styles
│   ├── index.html
│   ├── vite.config.js
│   └── package.json
├── models/                  # Mongoose models
│   ├── User.js
│   └── Task.js
├── routes/                  # Express routes
│   ├── auth.js
│   └── tasks.js
├── middleware/              # Custom middleware
│   └── auth.js
├── server.js                # Express server
├── package.json
├── .env.example
├── .gitignore
└── README.md
```

## 🔌 API Endpoints

### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login user
- `GET /api/auth/me` - Get current user (Protected)

### Tasks
- `GET /api/tasks` - Get all tasks (Protected)
- `GET /api/tasks/:id` - Get single task (Protected)
- `POST /api/tasks` - Create new task (Protected)
- `PUT /api/tasks/:id` - Update task (Protected)
- `DELETE /api/tasks/:id` - Delete task (Protected)
- `GET /api/tasks/stats/overview` - Get task statistics (Protected)

### Query Parameters (GET /api/tasks)
- `status` - Filter by status (pending, in-progress, completed)
- `priority` - Filter by priority (low, medium, high)
- `search` - Search in title and description
- `sortBy` - Sort field (createdAt, dueDate, priority, title)
- `order` - Sort order (asc, desc)

## 🎯 Usage Examples

### Register a New User
```javascript
POST /api/auth/register
Content-Type: application/json

{
  "username": "john_doe",
  "email": "john@example.com",
  "password": "password123"
}
```

### Create a Task
```javascript
POST /api/tasks
Authorization: Bearer <token>
Content-Type: application/json

{
  "title": "Complete project documentation",
  "description": "Write comprehensive README",
  "status": "in-progress",
  "priority": "high",
  "dueDate": "2024-12-31",
  "tags": ["documentation", "urgent"]
}
```

### Update a Task
```javascript
PUT /api/tasks/:id
Authorization: Bearer <token>
Content-Type: application/json

{
  "status": "completed",
  "priority": "medium"
}
```

## 🔒 Authentication Flow

1. User registers with username, email, and password
2. Password is hashed using bcrypt
3. JWT token is generated and returned
4. Client stores token in localStorage
5. Token is sent in Authorization header for protected routes
6. Server validates token and attaches user to request

## 🎨 Screenshots

### Login Page
Clean and simple login interface with form validation.

### Dashboard
Complete task overview with statistics, filters, and task management.

### Task Modal
Create and edit tasks with all necessary fields.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the project
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👨‍💻 Author

Your Name
- GitHub: [@yourusername](https://github.com/yourusername)
- Email: your.email@example.com

## 🙏 Acknowledgments

- React documentation
- Express.js documentation
- MongoDB documentation
- All contributors who help improve this project

## 📞 Support

If you have any questions or need help, please open an issue in the GitHub repository.

---

Made with ❤️ by Your Name
