import { useState, useEffect } from 'react';
import { Activity, GitBranch, CheckCircle, AlertCircle, Clock } from 'lucide-react';

interface DashboardStats {
  totalProjects: number;
  activeJobs: number;
  completedJobs: number;
  failedJobs: number;
}

export default function FixItProDashboard() {
  const [stats, setStats] = useState<DashboardStats>({
    totalProjects: 0,
    activeJobs: 0,
    completedJobs: 0,
    failedJobs: 0
  });

  useEffect(() => {
    // TODO: Fetch real stats from API
    setStats({
      totalProjects: 0,
      activeJobs: 0,
      completedJobs: 0,
      failedJobs: 0
    });
  }, []);

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <div className="bg-gradient-to-r from-blue-600 to-indigo-600 text-white">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
          <h1 className="text-4xl font-bold mb-2">Vybekoderz Fix-It Pro</h1>
          <p className="text-blue-100 text-lg">
            AI-Powered Automated Software Engineering Platform
          </p>
        </div>
      </div>

      {/* Main Content */}
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* Stats Grid */}
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
          <StatCard
            icon={<GitBranch className="w-8 h-8" />}
            title="Total Projects"
            value={stats.totalProjects}
            color="blue"
          />
          <StatCard
            icon={<Clock className="w-8 h-8" />}
            title="Active Jobs"
            value={stats.activeJobs}
            color="yellow"
          />
          <StatCard
            icon={<CheckCircle className="w-8 h-8" />}
            title="Completed"
            value={stats.completedJobs}
            color="green"
          />
          <StatCard
            icon={<AlertCircle className="w-8 h-8" />}
            title="Failed"
            value={stats.failedJobs}
            color="red"
          />
        </div>

        {/* Quick Actions */}
        <div className="bg-white rounded-lg shadow p-6 mb-8">
          <h2 className="text-xl font-semibold mb-4">Quick Actions</h2>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
            <ActionButton
              href="/fixitpro/projects/new"
              title="Add New Project"
              description="Connect a GitHub repository"
              icon={<GitBranch />}
            />
            <ActionButton
              href="/fixitpro/projects"
              title="View Projects"
              description="Manage your repositories"
              icon={<Activity />}
            />
            <ActionButton
              href="/fixitpro/settings"
              title="Settings"
              description="Configure environments & API keys"
              icon={<CheckCircle />}
            />
          </div>
        </div>

        {/* Getting Started */}
        <div className="bg-white rounded-lg shadow p-6">
          <h2 className="text-xl font-semibold mb-4">Getting Started</h2>
          <div className="space-y-4">
            <Step
              number={1}
              title="Connect GitHub Repository"
              description="Add your repository and provide a GitHub access token"
            />
            <Step
              number={2}
              title="Configure Environment"
              description="Set up database credentials and environment variables for testing"
            />
            <Step
              number={3}
              title="Create a Job"
              description="Let AI fix bugs or implement features automatically"
            />
          </div>
        </div>
      </div>
    </div>
  );
}

function StatCard({ icon, title, value, color }: {
  icon: React.ReactNode;
  title: string;
  value: number;
  color: 'blue' | 'yellow' | 'green' | 'red';
}) {
  const colorClasses = {
    blue: 'bg-blue-50 text-blue-600',
    yellow: 'bg-yellow-50 text-yellow-600',
    green: 'bg-green-50 text-green-600',
    red: 'bg-red-50 text-red-600'
  };

  return (
    <div className="bg-white rounded-lg shadow p-6">
      <div className={`${colorClasses[color]} w-12 h-12 rounded-lg flex items-center justify-center mb-4`}>
        {icon}
      </div>
      <p className="text-gray-600 text-sm mb-1">{title}</p>
      <p className="text-3xl font-bold">{value}</p>
    </div>
  );
}

function ActionButton({ href, title, description, icon }: {
  href: string;
  title: string;
  description: string;
  icon: React.ReactNode;
}) {
  return (
    <a
      href={href}
      className="block p-4 border-2 border-gray-200 rounded-lg hover:border-blue-500 hover:bg-blue-50 transition-colors"
    >
      <div className="flex items-start">
        <div className="text-blue-600 mr-3">{icon}</div>
        <div>
          <h3 className="font-semibold text-gray-900">{title}</h3>
          <p className="text-sm text-gray-600 mt-1">{description}</p>
        </div>
      </div>
    </a>
  );
}

function Step({ number, title, description }: {
  number: number;
  title: string;
  description: string;
}) {
  return (
    <div className="flex items-start">
      <div className="flex-shrink-0 w-8 h-8 bg-blue-600 text-white rounded-full flex items-center justify-center font-bold">
        {number}
      </div>
      <div className="ml-4">
        <h3 className="font-semibold text-gray-900">{title}</h3>
        <p className="text-sm text-gray-600 mt-1">{description}</p>
      </div>
    </div>
  );
}
