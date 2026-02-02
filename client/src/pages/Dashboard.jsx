import React, { useState, useEffect } from 'react';
import { toast } from 'react-toastify';
import { FaPlus, FaEdit, FaTrash, FaSearch, FaTasks } from 'react-icons/fa';
import { taskAPI } from '../services/api';
import TaskModal from '../components/TaskModal';

const Dashboard = () => {
  const [tasks, setTasks] = useState([]);
  const [stats, setStats] = useState(null);
  const [loading, setLoading] = useState(true);
  const [isModalOpen, setIsModalOpen] = useState(false);
  const [selectedTask, setSelectedTask] = useState(null);
  const [filters, setFilters] = useState({
    search: '',
    status: '',
    priority: '',
    sortBy: 'createdAt',
    order: 'desc'
  });

  useEffect(() => {
    fetchTasks();
    fetchStats();
  }, [filters]);

  const fetchTasks = async () => {
    try {
      setLoading(true);
      const data = await taskAPI.getTasks(filters);
      setTasks(data.tasks);
    } catch (error) {
      toast.error('Failed to fetch tasks');
    } finally {
      setLoading(false);
    }
  };

  const fetchStats = async () => {
    try {
      const data = await taskAPI.getStats();
      setStats(data);
    } catch (error) {
      console.error('Failed to fetch stats');
    }
  };

  const handleCreateTask = async (taskData) => {
    try {
      await taskAPI.createTask(taskData);
      toast.success('Task created successfully');
      setIsModalOpen(false);
      fetchTasks();
      fetchStats();
    } catch (error) {
      toast.error(error.response?.data?.message || 'Failed to create task');
    }
  };

  const handleUpdateTask = async (taskData) => {
    try {
      await taskAPI.updateTask(selectedTask._id, taskData);
      toast.success('Task updated successfully');
      setIsModalOpen(false);
      setSelectedTask(null);
      fetchTasks();
      fetchStats();
    } catch (error) {
      toast.error(error.response?.data?.message || 'Failed to update task');
    }
  };

  const handleDeleteTask = async (taskId) => {
    if (!window.confirm('Are you sure you want to delete this task?')) {
      return;
    }

    try {
      await taskAPI.deleteTask(taskId);
      toast.success('Task deleted successfully');
      fetchTasks();
      fetchStats();
    } catch (error) {
      toast.error('Failed to delete task');
    }
  };

  const handleEditTask = (task) => {
    setSelectedTask(task);
    setIsModalOpen(true);
  };

  const handleFilterChange = (e) => {
    setFilters({
      ...filters,
      [e.target.name]: e.target.value
    });
  };

  const formatDate = (dateString) => {
    if (!dateString) return 'No due date';
    const date = new Date(dateString);
    return date.toLocaleDateString('en-US', { 
      year: 'numeric', 
      month: 'short', 
      day: 'numeric' 
    });
  };

  return (
    <div className="dashboard-container">
      <div className="container">
        <div className="dashboard-header">
          <h1>My Tasks</h1>
          <button 
            className="btn btn-primary"
            onClick={() => {
              setSelectedTask(null);
              setIsModalOpen(true);
            }}
          >
            <FaPlus />
            New Task
          </button>
        </div>

        {stats && (
          <div className="stats-grid">
            <div className="stat-card" style={{ borderLeftColor: '#6366f1' }}>
              <h3>Total Tasks</h3>
              <div className="stat-value">{stats.total}</div>
            </div>
            <div className="stat-card" style={{ borderLeftColor: '#f59e0b' }}>
              <h3>Pending</h3>
              <div className="stat-value">{stats.pending}</div>
            </div>
            <div className="stat-card" style={{ borderLeftColor: '#3b82f6' }}>
              <h3>In Progress</h3>
              <div className="stat-value">{stats.inProgress}</div>
            </div>
            <div className="stat-card" style={{ borderLeftColor: '#10b981' }}>
              <h3>Completed</h3>
              <div className="stat-value">{stats.completed}</div>
            </div>
          </div>
        )}

        <div className="filters-section">
          <div className="filters-grid">
            <div className="input-group">
              <label htmlFor="search">
                <FaSearch style={{ marginRight: '0.5rem' }} />
                Search
              </label>
              <input
                type="text"
                id="search"
                name="search"
                value={filters.search}
                onChange={handleFilterChange}
                placeholder="Search tasks..."
              />
            </div>

            <div className="input-group">
              <label htmlFor="status">Status</label>
              <select
                id="status"
                name="status"
                value={filters.status}
                onChange={handleFilterChange}
              >
                <option value="">All Statuses</option>
                <option value="pending">Pending</option>
                <option value="in-progress">In Progress</option>
                <option value="completed">Completed</option>
              </select>
            </div>

            <div className="input-group">
              <label htmlFor="priority">Priority</label>
              <select
                id="priority"
                name="priority"
                value={filters.priority}
                onChange={handleFilterChange}
              >
                <option value="">All Priorities</option>
                <option value="low">Low</option>
                <option value="medium">Medium</option>
                <option value="high">High</option>
              </select>
            </div>

            <div className="input-group">
              <label htmlFor="sortBy">Sort By</label>
              <select
                id="sortBy"
                name="sortBy"
                value={filters.sortBy}
                onChange={handleFilterChange}
              >
                <option value="createdAt">Date Created</option>
                <option value="dueDate">Due Date</option>
                <option value="priority">Priority</option>
                <option value="title">Title</option>
              </select>
            </div>
          </div>
        </div>

        <div className="tasks-section">
          <div className="tasks-header">
            <h2>
              <FaTasks style={{ marginRight: '0.5rem' }} />
              Tasks ({tasks.length})
            </h2>
          </div>

          {loading ? (
            <div className="loading">
              <div className="spinner"></div>
            </div>
          ) : tasks.length === 0 ? (
            <div className="empty-state">
              <div className="empty-state-icon">📋</div>
              <h3>No tasks found</h3>
              <p>Create your first task to get started!</p>
            </div>
          ) : (
            <div className="tasks-grid">
              {tasks.map((task) => (
                <div key={task._id} className="task-card">
                  <div className="task-card-header">
                    <div>
                      <h3 className="task-card-title">{task.title}</h3>
                      {task.description && (
                        <p className="task-card-description">{task.description}</p>
                      )}
                    </div>
                  </div>

                  <div className="task-card-meta">
                    <span className={`badge badge-${task.status}`}>
                      {task.status}
                    </span>
                    <span className={`badge badge-${task.priority}`}>
                      {task.priority}
                    </span>
                    {task.dueDate && (
                      <span className="badge" style={{ backgroundColor: '#e0e7ff', color: '#3730a3' }}>
                        📅 {formatDate(task.dueDate)}
                      </span>
                    )}
                  </div>

                  {task.tags && task.tags.length > 0 && (
                    <div className="task-card-meta">
                      {task.tags.map((tag, index) => (
                        <span key={index} className="badge" style={{ backgroundColor: '#f3f4f6', color: '#374151' }}>
                          {tag}
                        </span>
                      ))}
                    </div>
                  )}

                  <div className="task-card-actions">
                    <button
                      className="btn btn-primary"
                      onClick={() => handleEditTask(task)}
                    >
                      <FaEdit />
                      Edit
                    </button>
                    <button
                      className="btn btn-danger"
                      onClick={() => handleDeleteTask(task._id)}
                    >
                      <FaTrash />
                      Delete
                    </button>
                  </div>
                </div>
              ))}
            </div>
          )}
        </div>
      </div>

      <TaskModal
        isOpen={isModalOpen}
        onClose={() => {
          setIsModalOpen(false);
          setSelectedTask(null);
        }}
        onSubmit={selectedTask ? handleUpdateTask : handleCreateTask}
        task={selectedTask}
      />
    </div>
  );
};

export default Dashboard;
