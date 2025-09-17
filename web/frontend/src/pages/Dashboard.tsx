import React, { useEffect, useState } from 'react';
import { useAuth } from '../contexts/AuthContext';
import { ApiInfo } from '../types';
import apiService from '../services/api';
import { 
  Activity, 
  Server, 
  Database, 
  Users, 
  GitBranch, 
  FileText,
  FolderOpen,
  CheckCircle,
  AlertCircle,
  TrendingUp,
  Clock,
  Zap,
  Shield
} from 'lucide-react';

const Dashboard: React.FC = () => {
  const { user } = useAuth();
  const [apiInfo, setApiInfo] = useState<ApiInfo | null>(null);
  const [isLoading, setIsLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    const fetchApiInfo = async () => {
      try {
        const info = await apiService.getApiInfo();
        setApiInfo(info);
      } catch (err: any) {
        setError('Failed to fetch API information');
        console.error('API Info error:', err);
      } finally {
        setIsLoading(false);
      }
    };

    fetchApiInfo();
  }, []);

  if (isLoading) {
    return (
      <div className="p-6 max-w-7xl mx-auto">
        <div className="animate-pulse space-y-6">
          <div className="h-8 bg-gray-200 rounded-lg w-1/3"></div>
          <div className="h-4 bg-gray-200 rounded w-1/2"></div>
          <div className="grid grid-cols-1 gap-6 sm:grid-cols-2 lg:grid-cols-4">
            {[...Array(4)].map((_, i) => (
              <div key={i} className="bg-white rounded-xl shadow-xl border border-gray-100 h-32"></div>
            ))}
          </div>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-full bg-gradient-to-br from-slate-50 to-stone-100">
      <div className="p-6 max-w-7xl mx-auto space-y-8">
        {/* Welcome Header */}
        <div className="text-center lg:text-left animate-fade-in">
          <h1 className="text-4xl font-bold text-gray-900 mb-2">
            Welcome back, <span className="text-blue-600">{user?.username}</span>! 🚀
          </h1>
          <p className="text-lg text-gray-600 max-w-2xl">
            VibeDev Development Environment Management System - Your central hub for project orchestration and development workflows.
          </p>
        </div>

        {error && (
          <div className="bg-white rounded-xl shadow-lg border border-gray-100 border-l-4 border-l-red-500 bg-red-50 p-4 animate-slide-up">
            <div className="flex items-center">
              <AlertCircle className="h-5 w-5 text-red-600 mr-3" />
              <span className="text-red-800 font-medium">{error}</span>
            </div>
          </div>
        )}

        {/* Stats Overview */}
        <div className="grid grid-cols-1 gap-6 sm:grid-cols-2 lg:grid-cols-4">
          <div className="stat-card bg-gradient-to-br from-blue-50 to-blue-100 border-blue-200">
            <div className="flex items-center justify-between">
              <div className="flex-1">
                <dt className="text-sm font-medium text-blue-700 mb-1">Projects</dt>
                <dd className="text-3xl font-bold text-blue-900">0</dd>
                <div className="flex items-center mt-2 text-xs text-blue-600">
                  <TrendingUp className="h-3 w-3 mr-1" />
                  Ready to create
                </div>
              </div>
              <div className="p-3 bg-gradient-to-br from-blue-500 to-blue-600 rounded-xl shadow-lg">
                <FolderOpen className="h-6 w-6 text-white" />
              </div>
            </div>
          </div>

          <div className="stat-card bg-gradient-to-br from-emerald-50 to-emerald-100 border-emerald-200">
            <div className="flex items-center justify-between">
              <div className="flex-1">
                <dt className="text-sm font-medium text-emerald-700 mb-1">Active Branches</dt>
                <dd className="text-3xl font-bold text-emerald-900">0</dd>
                <div className="flex items-center mt-2 text-xs text-emerald-600">
                  <Clock className="h-3 w-3 mr-1" />
                  No active work
                </div>
              </div>
              <div className="p-3 bg-gradient-to-br from-emerald-500 to-emerald-600 rounded-xl shadow-lg">
                <GitBranch className="h-6 w-6 text-white" />
              </div>
            </div>
          </div>

          <div className="stat-card bg-gradient-to-br from-purple-50 to-purple-100 border-purple-200">
            <div className="flex items-center justify-between">
              <div className="flex-1">
                <dt className="text-sm font-medium text-purple-700 mb-1">Notes</dt>
                <dd className="text-3xl font-bold text-purple-900">0</dd>
                <div className="flex items-center mt-2 text-xs text-purple-600">
                  <FileText className="h-3 w-3 mr-1" />
                  Start documenting
                </div>
              </div>
              <div className="p-3 bg-gradient-to-br from-purple-500 to-purple-600 rounded-xl shadow-lg">
                <FileText className="h-6 w-6 text-white" />
              </div>
            </div>
          </div>

          <div className="stat-card bg-gradient-to-br from-green-50 to-green-100 border-green-200">
            <div className="flex items-center justify-between">
              <div className="flex-1">
                <dt className="text-sm font-medium text-green-700 mb-1">System Status</dt>
                <dd className="text-2xl font-bold text-green-900">Online</dd>
                <div className="flex items-center mt-2 text-xs text-green-600">
                  <Shield className="h-3 w-3 mr-1" />
                  All systems operational
                </div>
              </div>
              <div className="p-3 bg-gradient-to-br from-green-500 to-green-600 rounded-xl shadow-lg">
                <Activity className="h-6 w-6 text-white" />
              </div>
            </div>
          </div>
        </div>

        {/* System Information */}
        {apiInfo && (
          <div className="card-elevated">
            <div className="p-8">
              <div className="flex items-center mb-6">
                <div className="p-3 bg-gradient-to-br from-slate-700 to-slate-800 rounded-xl shadow-lg mr-4">
                  <Server className="h-6 w-6 text-white" />
                </div>
                <div>
                  <h3 className="text-xl font-bold text-gray-900">System Information</h3>
                  <p className="text-gray-600">Current server status and configuration</p>
                </div>
              </div>
              
              <div className="grid grid-cols-1 gap-8 lg:grid-cols-2">
                <div className="space-y-4">
                  <h4 className="text-sm font-semibold text-gray-700 uppercase tracking-wide mb-4 flex items-center">
                    <Database className="h-4 w-4 mr-2 text-gray-500" />
                    Server Details
                  </h4>
                  <div className="space-y-3">
                    <div className="flex items-center justify-between py-2 px-3 bg-gray-50 rounded-lg">
                      <span className="text-sm text-gray-600">Host</span>
                      <span className="text-sm font-mono font-medium text-gray-900 bg-white px-2 py-1 rounded border">
                        {apiInfo.server.host}:{apiInfo.server.port}
                      </span>
                    </div>
                    <div className="flex items-center justify-between py-2 px-3 bg-gray-50 rounded-lg">
                      <span className="text-sm text-gray-600">API Version</span>
                      <span className="text-sm font-mono font-medium text-gray-900 bg-white px-2 py-1 rounded border">
                        {apiInfo.api_version}
                      </span>
                    </div>
                  </div>
                </div>
                
                <div className="space-y-4">
                  <h4 className="text-sm font-semibold text-gray-700 uppercase tracking-wide mb-4 flex items-center">
                    <Zap className="h-4 w-4 mr-2 text-gray-500" />
                    Features
                  </h4>
                  <div className="grid grid-cols-1 gap-3">
                    {Object.entries(apiInfo.features).map(([feature, enabled]) => (
                      <div key={feature} className="flex items-center justify-between py-2 px-3 bg-gray-50 rounded-lg">
                        <span className="text-sm text-gray-700 capitalize flex items-center">
                          {enabled ? (
                            <CheckCircle className="h-4 w-4 mr-2 text-green-600" />
                          ) : (
                            <AlertCircle className="h-4 w-4 mr-2 text-red-500" />
                          )}
                          {feature.replace(/_/g, ' ')}
                        </span>
                        <span className={`px-2 py-1 rounded-full text-xs font-medium ${
                          enabled 
                            ? 'bg-green-100 text-green-800' 
                            : 'bg-red-100 text-red-800'
                        }`}>
                          {enabled ? 'Enabled' : 'Disabled'}
                        </span>
                      </div>
                    ))}
                  </div>
                </div>
              </div>
            </div>
          </div>
        )}

        {/* Quick Actions */}
        <div className="card-elevated">
          <div className="p-8">
            <div className="flex items-center mb-6">
              <div className="p-3 bg-gradient-to-br from-blue-600 to-purple-600 rounded-xl shadow-lg mr-4">
                <Zap className="h-6 w-6 text-white" />
              </div>
              <div>
                <h3 className="text-xl font-bold text-gray-900">Quick Actions</h3>
                <p className="text-gray-600">Get started with these common tasks</p>
              </div>
            </div>
            <div className="grid grid-cols-1 gap-4 sm:grid-cols-3">
              <button className="btn-primary group">
                <FolderOpen className="h-4 w-4 mr-2 group-hover:scale-110 transition-transform duration-200" />
                New Project
              </button>
              <button className="btn-secondary group">
                <GitBranch className="h-4 w-4 mr-2 group-hover:scale-110 transition-transform duration-200" />
                Create Branch
              </button>
              <button className="btn-secondary group">
                <FileText className="h-4 w-4 mr-2 group-hover:scale-110 transition-transform duration-200" />
                Write Note
              </button>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Dashboard;
