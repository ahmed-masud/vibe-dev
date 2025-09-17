export interface User {
  id: string;
  username: string;
  email?: string;
  is_active: boolean;
  is_superuser: boolean;
}

export interface AuthResponse {
  access_token: string;
  token_type: string;
  user: User;
}

export interface Project {
  id: string;
  name: string;
  description?: string;
  path: string;
  created_at: string;
  updated_at: string;
  is_active: boolean;
}

export interface Branch {
  id: string;
  name: string;
  project_id: string;
  description?: string;
  status: 'active' | 'merged' | 'abandoned';
  created_at: string;
  updated_at: string;
}

export interface Note {
  id: string;
  title: string;
  content: string;
  type: 'daily' | 'feature' | 'bug' | 'general';
  project_id?: string;
  created_at: string;
  updated_at: string;
}

export interface ApiInfo {
  api_version: string;
  server: {
    host: string;
    port: number;
    reload: boolean;
  };
  features: {
    authentication: boolean;
    project_management: boolean;
    branch_solver: boolean;
    note_system: boolean;
    real_time_testing: boolean;
  };
  endpoints: {
    auth: string;
    projects: string;
    branches: string;
    notes: string;
  };
}
