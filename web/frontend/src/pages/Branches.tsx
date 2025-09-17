import React from 'react';
import { GitBranch, Plus } from 'lucide-react';

const Branches: React.FC = () => {
  return (
    <div className="p-6">
      <div className="sm:flex sm:items-center">
        <div className="sm:flex-auto">
          <h1 className="text-2xl font-semibold text-gray-900">Branch Solver</h1>
          <p className="mt-2 text-sm text-gray-700">
            Manage branch solver sessions and solution experiments.
          </p>
        </div>
        <div className="mt-4 sm:mt-0 sm:ml-16 sm:flex-none">
          <button
            type="button"
            className="inline-flex items-center justify-center rounded-md border border-transparent bg-indigo-600 px-4 py-2 text-sm font-medium text-white shadow-sm hover:bg-indigo-700 focus:outline-none focus:ring-2 focus:ring-indigo-500 focus:ring-offset-2 sm:w-auto"
          >
            <Plus className="h-4 w-4 mr-2" />
            New Session
          </button>
        </div>
      </div>
      
      <div className="mt-8">
        <div className="text-center">
          <GitBranch className="mx-auto h-12 w-12 text-gray-400" />
          <h3 className="mt-2 text-sm font-medium text-gray-900">No branch sessions</h3>
          <p className="mt-1 text-sm text-gray-500">
            Create a branch solver session to explore multiple solution paths.
          </p>
        </div>
      </div>
    </div>
  );
};

export default Branches;
