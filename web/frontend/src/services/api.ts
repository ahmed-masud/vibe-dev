import axios, { AxiosInstance, AxiosResponse } from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://192.168.1.161:9010';

class ApiService {
  private api: AxiosInstance;

  constructor() {
    this.api = axios.create({
      baseURL: API_BASE_URL,
      headers: {
        'Content-Type': 'application/json',
      },
    });

    // Request interceptor to add auth token
    this.api.interceptors.request.use(
      (config) => {
        const token = localStorage.getItem('access_token');
        if (token) {
          config.headers.Authorization = `Bearer ${token}`;
        }
        return config;
      },
      (error) => {
        return Promise.reject(error);
      }
    );

    // Response interceptor for error handling
    this.api.interceptors.response.use(
      (response) => response,
      (error) => {
        if (error.response?.status === 401) {
          localStorage.removeItem('access_token');
          window.location.href = '/login';
        }
        return Promise.reject(error);
      }
    );
  }

  // Auth endpoints
  async login(username: string, password: string) {
    const formData = new FormData();
    formData.append('username', username);
    formData.append('password', password);
    
    const response = await this.api.post('/api/auth/login', formData, {
      headers: {
        'Content-Type': 'application/x-www-form-urlencoded',
      },
    });
    return response.data;
  }

  async getCurrentUser() {
    const response = await this.api.get('/api/auth/me');
    return response.data;
  }

  // API info
  async getApiInfo() {
    const response = await this.api.get('/api/info');
    return response.data;
  }

  // Health check
  async getHealth() {
    const response = await this.api.get('/health');
    return response.data;
  }

  // Projects endpoints
  async getProjects() {
    const response = await this.api.get('/api/projects');
    return response.data;
  }

  async getProject(id: string) {
    const response = await this.api.get(`/api/projects/${id}`);
    return response.data;
  }

  async createProject(project: any) {
    const response = await this.api.post('/api/projects', project);
    return response.data;
  }

  async updateProject(id: string, project: any) {
    const response = await this.api.put(`/api/projects/${id}`, project);
    return response.data;
  }

  async deleteProject(id: string) {
    const response = await this.api.delete(`/api/projects/${id}`);
    return response.data;
  }

  // Branches endpoints
  async getBranches() {
    const response = await this.api.get('/api/branches');
    return response.data;
  }

  async getBranch(id: string) {
    const response = await this.api.get(`/api/branches/${id}`);
    return response.data;
  }

  async createBranch(branch: any) {
    const response = await this.api.post('/api/branches', branch);
    return response.data;
  }

  // Notes endpoints
  async getNotes() {
    const response = await this.api.get('/api/notes');
    return response.data;
  }

  async getNote(id: string) {
    const response = await this.api.get(`/api/notes/${id}`);
    return response.data;
  }

  async createNote(note: any) {
    const response = await this.api.post('/api/notes', note);
    return response.data;
  }

  async updateNote(id: string, note: any) {
    const response = await this.api.put(`/api/notes/${id}`, note);
    return response.data;
  }

  async deleteNote(id: string) {
    const response = await this.api.delete(`/api/notes/${id}`);
    return response.data;
  }
}

export const apiService = new ApiService();
export default apiService;
