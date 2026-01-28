import { useState, useEffect } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import {
  ArrowLeft,
  Plus,
  CheckCircle,
  XCircle,
  Clock,
  AlertCircle,
  ExternalLink
} from 'lucide-react';

interface Project {
  id: number;
  name: string;
  github_repo: string;
}

interface Job {
  id: number;
  job_type: string;
  status: string;
  issue_number: number | null;
  issue_title: string | null;
  issue_body: string | null;
  created_at: string;
  started_at: string | null;
  completed_at: string | null;
  error_message: string | null;
}

export default function ProjectDetail() {
  const { projectId } = useParams();
  const navigate = useNavigate();
  const [project, setProject] = useState<Project | null>(null);
  const [jobs, setJobs] = useState<Job[]>([]);
  const [loading, setLoading] = useState(true);
  const [showNewJob, setShowNewJob] = useState(false);

  useEffect(() => {
    fetchProjectAndJobs();
  }, [projectId]);

  const fetchProjectAndJobs = async () => {
    try {
      const token = localStorage.getItem('access_token');

      // Fetch project
      const projectRes = await fetch(`/api/v1/projects/${projectId}`, {
        headers: { Authorization: `Bearer ${token}` }
      });
      if (projectRes.ok) {
        const projectData = await projectRes.json();
        setProject(projectData);
      }

      // Fetch jobs
      const jobsRes = await fetch(`/api/v1/projects/${projectId}/jobs`, {
        headers: { Authorization: `Bearer ${token}` }
      });
      if (jobsRes.ok) {
        const jobsData = await jobsRes.json();
        setJobs(jobsData);
      }

      setLoading(false);
    } catch (error) {
      console.error('Error fetching data:', error);
      setLoading(false);
    }
  };

  if (loading) {
    return <div className="flex items-center justify-center min-h-screen">Loading...</div>;
  }

  if (!project) {
    return <div className="flex items-center justify-center min-h-screen">Project not found</div>;
  }

  return (
    <div className="min-h-screen bg-gray-50">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* Header */}
        <button
          onClick={() => navigate('/fixitpro/projects')}
          className="flex items-center gap-2 text-gray-600 hover:text-gray-900 mb-4"
        >
          <ArrowLeft className="w-5 h-5" />
          Back to Projects
        </button>

        <div className="flex justify-between items-start mb-8">
          <div>
            <h1 className="text-3xl font-bold text-gray-900">{project.name}</h1>
            <a
              href={`https://github.com/${project.github_repo}`}
              target="_blank"
              rel="noopener noreferrer"
              className="text-blue-600 hover:underline flex items-center gap-1 mt-1"
            >
              {project.github_repo}
              <ExternalLink className="w-4 h-4" />
            </a>
          </div>
          <button
            onClick={() => setShowNewJob(true)}
            className="bg-blue-600 text-white px-4 py-2 rounded-lg hover:bg-blue-700 flex items-center gap-2"
          >
            <Plus className="w-5 h-5" />
            New Job
          </button>
        </div>

        {/* Jobs List */}
        {jobs.length === 0 ? (
          <EmptyState onCreateJob={() => setShowNewJob(true)} />
        ) : (
          <div className="space-y-4">
            {jobs.map((job) => (
              <JobCard key={job.id} job={job} projectRepo={project.github_repo} />
            ))}
          </div>
        )}

        {/* New Job Modal */}
        {showNewJob && (
          <NewJobModal
            projectId={Number(projectId)}
            onClose={() => setShowNewJob(false)}
            onSuccess={fetchProjectAndJobs}
          />
        )}
      </div>
    </div>
  );
}

function JobCard({ job, projectRepo }: { job: Job; projectRepo: string }) {
  const statusConfig = {
    pending: { icon: Clock, color: 'bg-yellow-100 text-yellow-800', label: 'Pending' },
    running: { icon: Clock, color: 'bg-blue-100 text-blue-800', label: 'Running' },
    completed: { icon: CheckCircle, color: 'bg-green-100 text-green-800', label: 'Completed' },
    failed: { icon: XCircle, color: 'bg-red-100 text-red-800', label: 'Failed' }
  };

  const config = statusConfig[job.status as keyof typeof statusConfig] || statusConfig.pending;
  const StatusIcon = config.icon;

  return (
    <div className="bg-white rounded-lg shadow p-6">
      <div className="flex items-start justify-between mb-4">
        <div className="flex-1">
          <div className="flex items-center gap-3 mb-2">
            <span className={`px-3 py-1 rounded-full text-xs font-medium ${config.color}`}>
              <StatusIcon className="w-3 h-3 inline mr-1" />
              {config.label}
            </span>
            <span className="px-3 py-1 bg-gray-100 text-gray-700 rounded-full text-xs font-medium">
              {job.job_type.replace('_', ' ')}
            </span>
          </div>
          <h3 className="text-lg font-semibold text-gray-900 mb-1">
            {job.issue_title || `Job #${job.id}`}
          </h3>
          {job.issue_body && (
            <p className="text-gray-600 text-sm line-clamp-2">{job.issue_body}</p>
          )}
        </div>
        {job.issue_number && (
          <a
            href={`https://github.com/${projectRepo}/issues/${job.issue_number}`}
            target="_blank"
            rel="noopener noreferrer"
            className="text-blue-600 hover:underline text-sm flex items-center gap-1"
          >
            #{job.issue_number}
            <ExternalLink className="w-3 h-3" />
          </a>
        )}
      </div>

      <div className="flex items-center gap-4 text-sm text-gray-500">
        <span>Created: {new Date(job.created_at).toLocaleString()}</span>
        {job.completed_at && (
          <span>Completed: {new Date(job.completed_at).toLocaleString()}</span>
        )}
      </div>

      {job.error_message && (
        <div className="mt-4 p-3 bg-red-50 rounded-lg">
          <div className="flex items-start gap-2">
            <AlertCircle className="w-5 h-5 text-red-600 flex-shrink-0 mt-0.5" />
            <div>
              <p className="text-sm font-medium text-red-800">Error</p>
              <p className="text-sm text-red-600 mt-1">{job.error_message}</p>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}

function EmptyState({ onCreateJob }: { onCreateJob: () => void }) {
  return (
    <div className="bg-white rounded-lg shadow text-center py-12">
      <Clock className="w-16 h-16 text-gray-400 mx-auto mb-4" />
      <h2 className="text-xl font-semibold text-gray-900 mb-2">No jobs yet</h2>
      <p className="text-gray-600 mb-6">
        Create a job to automatically fix bugs or implement features
      </p>
      <button
        onClick={onCreateJob}
        className="bg-blue-600 text-white px-6 py-3 rounded-lg hover:bg-blue-700 inline-flex items-center gap-2"
      >
        <Plus className="w-5 h-5" />
        Create Your First Job
      </button>
    </div>
  );
}

function NewJobModal({
  projectId,
  onClose,
  onSuccess
}: {
  projectId: number;
  onClose: () => void;
  onSuccess: () => void;
}) {
  const [formData, setFormData] = useState({
    job_type: 'fix_bug',
    issue_number: '',
    issue_title: '',
    issue_body: ''
  });
  const [submitting, setSubmitting] = useState(false);
  const [error, setError] = useState('');

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setSubmitting(true);
    setError('');

    try {
      const response = await fetch(`/api/v1/projects/${projectId}/jobs`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          Authorization: `Bearer ${localStorage.getItem('access_token')}`
        },
        body: JSON.stringify({
          job_type: formData.job_type,
          issue_number: formData.issue_number ? parseInt(formData.issue_number) : null,
          issue_title: formData.issue_title,
          issue_body: formData.issue_body
        })
      });

      if (!response.ok) {
        const data = await response.json();
        throw new Error(data.detail || 'Failed to create job');
      }

      onSuccess();
      onClose();
    } catch (err: any) {
      setError(err.message);
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center p-4 z-50">
      <div className="bg-white rounded-lg max-w-md w-full p-6 max-h-[90vh] overflow-y-auto">
        <h2 className="text-2xl font-bold mb-4">Create New Job</h2>

        <form onSubmit={handleSubmit} className="space-y-4">
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">Job Type</label>
            <select
              value={formData.job_type}
              onChange={(e) => setFormData({ ...formData, job_type: e.target.value })}
              className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            >
              <option value="fix_bug">Fix Bug</option>
              <option value="implement_feature">Implement Feature</option>
              <option value="answer_question">Answer Question</option>
            </select>
          </div>

          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">
              GitHub Issue Number (optional)
            </label>
            <input
              type="number"
              value={formData.issue_number}
              onChange={(e) => setFormData({ ...formData, issue_number: e.target.value })}
              className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
              placeholder="123"
            />
          </div>

          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">Title</label>
            <input
              type="text"
              required
              value={formData.issue_title}
              onChange={(e) => setFormData({ ...formData, issue_title: e.target.value })}
              className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
              placeholder="Bug: Login form not validating"
            />
          </div>

          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">Description</label>
            <textarea
              required
              rows={4}
              value={formData.issue_body}
              onChange={(e) => setFormData({ ...formData, issue_body: e.target.value })}
              className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
              placeholder="Describe the bug or feature in detail..."
            />
          </div>

          {error && <div className="bg-red-50 text-red-600 p-3 rounded-lg text-sm">{error}</div>}

          <div className="flex gap-3 pt-4">
            <button
              type="button"
              onClick={onClose}
              className="flex-1 px-4 py-2 border border-gray-300 rounded-lg hover:bg-gray-50"
            >
              Cancel
            </button>
            <button
              type="submit"
              disabled={submitting}
              className="flex-1 bg-blue-600 text-white px-4 py-2 rounded-lg hover:bg-blue-700 disabled:opacity-50"
            >
              {submitting ? 'Creating...' : 'Create Job'}
            </button>
          </div>
        </form>
      </div>
    </div>
  );
}
