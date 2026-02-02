import axios from 'axios';

const API_URL = '/api';

// Task API
export const taskAPI = {
  // Get all tasks
  getTasks: async (filters = {}) => {
    const params = new URLSearchParams(filters);
    const response = await axios.get(`${API_URL}/tasks?${params}`);
    return response.data;
  },

  // Get single task
  getTask: async (id) => {
    const response = await axios.get(`${API_URL}/tasks/${id}`);
    return response.data;
  },

  // Create task
  createTask: async (taskData) => {
    const response = await axios.post(`${API_URL}/tasks`, taskData);
    return response.data;
  },

  // Update task
  updateTask: async (id, taskData) => {
    const response = await axios.put(`${API_URL}/tasks/${id}`, taskData);
    return response.data;
  },

  // Delete task
  deleteTask: async (id) => {
    const response = await axios.delete(`${API_URL}/tasks/${id}`);
    return response.data;
  },

  // Get statistics
  getStats: async () => {
    const response = await axios.get(`${API_URL}/tasks/stats/overview`);
    return response.data;
  }
};

export default {
  taskAPI
};
