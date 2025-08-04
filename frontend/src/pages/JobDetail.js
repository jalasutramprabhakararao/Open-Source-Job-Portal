import React, { useState, useEffect } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { useAuth } from '../contexts/AuthContext';
import { 
  MapPin, 
  Clock, 
  DollarSign, 
  Briefcase, 
  Building, 
  Users, 
  Calendar,
  CheckCircle,
  AlertCircle
} from 'lucide-react';
import axios from 'axios';
import { toast } from 'react-toastify';
import LoadingSpinner from '../components/common/LoadingSpinner';

const JobDetail = () => {
  const { id } = useParams();
  const { user, isAuthenticated, isJobSeeker } = useAuth();
  const navigate = useNavigate();
  const [job, setJob] = useState(null);
  const [loading, setLoading] = useState(true);
  const [applying, setApplying] = useState(false);
  const [hasApplied, setHasApplied] = useState(false);
  const [showApplicationModal, setShowApplicationModal] = useState(false);
  const [applicationData, setApplicationData] = useState({
    cover_letter: '',
    resume: null
  });

  useEffect(() => {
    fetchJobDetail();
    if (isAuthenticated && isJobSeeker) {
      checkApplicationStatus();
    }
  }, [id, isAuthenticated]);

  const fetchJobDetail = async () => {
    try {
      const response = await axios.get(`/jobs/${id}/`);
      setJob(response.data);
    } catch (error) {
      console.error('Error fetching job detail:', error);
      toast.error('Job not found');
      navigate('/jobs');
    } finally {
      setLoading(false);
    }
  };

  const checkApplicationStatus = async () => {
    try {
      const response = await axios.get('/applications/my-applications/');
      const applications = response.data.results || [];
      const existingApplication = applications.find(app => app.job === parseInt(id));
      setHasApplied(!!existingApplication);
    } catch (error) {
      console.error('Error checking application status:', error);
    }
  };

  const handleApply = async () => {
    if (!isAuthenticated) {
      navigate('/login', { state: { from: { pathname: `/jobs/${id}` } } });
      return;
    }

    if (!isJobSeeker) {
      toast.error('Only job seekers can apply for jobs');
      return;
    }

    setShowApplicationModal(true);
  };

  const submitApplication = async (e) => {
    e.preventDefault();
    setApplying(true);

    try {
      const formData = new FormData();
      formData.append('job', id);
      formData.append('cover_letter', applicationData.cover_letter);
      if (applicationData.resume) {
        formData.append('resume', applicationData.resume);
      }

      await axios.post('/applications/apply/', formData, {
        headers: {
          'Content-Type': 'multipart/form-data',
        },
      });

      toast.success('Application submitted successfully!');
      setHasApplied(true);
      setShowApplicationModal(false);
      setApplicationData({ cover_letter: '', resume: null });
    } catch (error) {
      const message = error.response?.data?.detail || 'Failed to submit application';
      toast.error(message);
    } finally {
      setApplying(false);
    }
  };

  const formatSalary = (min, max, currency = 'USD') => {
    if (!min && !max) return 'Salary not disclosed';
    if (min && max) return `${currency} ${min.toLocaleString()} - ${max.toLocaleString()}`;
    if (min) return `From ${currency} ${min.toLocaleString()}`;
    if (max) return `Up to ${currency} ${max.toLocaleString()}`;
  };

  const timeAgo = (dateString) => {
    const date = new Date(dateString);
    const now = new Date();
    const diffInHours = Math.floor((now - date) / (1000 * 60 * 60));
    
    if (diffInHours < 24) return `${diffInHours}h ago`;
    const diffInDays = Math.floor(diffInHours / 24);
    if (diffInDays < 7) return `${diffInDays}d ago`;
    const diffInWeeks = Math.floor(diffInDays / 7);
    return `${diffInWeeks}w ago`;
  };

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <LoadingSpinner size="lg" />
      </div>
    );
  }

  if (!job) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-center">
          <h2 className="text-2xl font-bold text-gray-900 mb-2">Job not found</h2>
          <p className="text-gray-600">The job you're looking for doesn't exist or has been removed.</p>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-50">
      <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* Job Header */}
        <div className="card mb-8">
          <div className="card-content">
            <div className="flex justify-between items-start mb-6">
              <div className="flex-1">
                <h1 className="text-3xl font-bold text-gray-900 mb-2">{job.title}</h1>
                <div className="flex items-center space-x-4 text-gray-600 mb-4">
                  <div className="flex items-center">
                    <Building className="h-5 w-5 mr-2" />
                    <span className="font-medium">{job.company_name}</span>
                  </div>
                  <div className="flex items-center">
                    <MapPin className="h-5 w-5 mr-2" />
                    <span>{job.location}</span>
                    {job.remote_allowed && (
                      <span className="ml-2 px-2 py-1 bg-green-100 text-green-800 rounded-full text-xs">
                        Remote
                      </span>
                    )}
                  </div>
                  <div className="flex items-center">
                    <Clock className="h-5 w-5 mr-2" />
                    <span>Posted {timeAgo(job.created_at)}</span>
                  </div>
                </div>
                
                <div className="flex flex-wrap gap-2 mb-4">
                  <span className="px-3 py-1 bg-primary-100 text-primary-800 rounded-full text-sm">
                    {job.job_type?.replace('_', ' ')}
                  </span>
                  <span className="px-3 py-1 bg-gray-100 text-gray-800 rounded-full text-sm">
                    {job.experience_level}
                  </span>
                  {job.category_name && (
                    <span className="px-3 py-1 bg-blue-100 text-blue-800 rounded-full text-sm">
                      {job.category_name}
                    </span>
                  )}
                </div>

                {(job.salary_min || job.salary_max) && (
                  <div className="flex items-center text-lg font-semibold text-green-600 mb-4">
                    <DollarSign className="h-5 w-5 mr-1" />
                    {formatSalary(job.salary_min, job.salary_max, job.currency)}
                  </div>
                )}
              </div>

              <div className="ml-8">
                {job.company_logo && (
                  <img
                    src={job.company_logo}
                    alt={`${job.company_name} logo`}
                    className="w-16 h-16 rounded-lg object-cover"
                  />
                )}
              </div>
            </div>

            {/* Application Button */}
            <div className="flex items-center justify-between border-t pt-6">
              <div className="flex items-center space-x-4 text-sm text-gray-600">
                <div className="flex items-center">
                  <Users className="h-4 w-4 mr-1" />
                  <span>{job.applications_count} applicants</span>
                </div>
                {job.application_deadline && (
                  <div className="flex items-center">
                    <Calendar className="h-4 w-4 mr-1" />
                    <span>Deadline: {new Date(job.application_deadline).toLocaleDateString()}</span>
                  </div>
                )}
              </div>

              <div>
                {hasApplied ? (
                  <div className="flex items-center text-green-600">
                    <CheckCircle className="h-5 w-5 mr-2" />
                    <span className="font-medium">Applied</span>
                  </div>
                ) : job.status === 'active' ? (
                  <button
                    onClick={handleApply}
                    className="btn-primary"
                  >
                    Apply Now
                  </button>
                ) : (
                  <div className="flex items-center text-gray-500">
                    <AlertCircle className="h-5 w-5 mr-2" />
                    <span>Position {job.status}</span>
                  </div>
                )}
              </div>
            </div>
          </div>
        </div>

        {/* Job Details */}
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
          <div className="lg:col-span-2 space-y-8">
            {/* Job Description */}
            <div className="card">
              <div className="card-header">
                <h2 className="card-title">Job Description</h2>
              </div>
              <div className="card-content">
                <div className="prose max-w-none">
                  <p className="whitespace-pre-wrap">{job.description}</p>
                </div>
              </div>
            </div>

            {/* Requirements */}
            <div className="card">
              <div className="card-header">
                <h2 className="card-title">Requirements</h2>
              </div>
              <div className="card-content">
                <div className="prose max-w-none">
                  <p className="whitespace-pre-wrap">{job.requirements}</p>
                </div>
              </div>
            </div>

            {/* Responsibilities */}
            {job.responsibilities && (
              <div className="card">
                <div className="card-header">
                  <h2 className="card-title">Responsibilities</h2>
                </div>
                <div className="card-content">
                  <div className="prose max-w-none">
                    <p className="whitespace-pre-wrap">{job.responsibilities}</p>
                  </div>
                </div>
              </div>
            )}

            {/* Skills Required */}
            {job.skills_required && (
              <div className="card">
                <div className="card-header">
                  <h2 className="card-title">Skills Required</h2>
                </div>
                <div className="card-content">
                  <div className="flex flex-wrap gap-2">
                    {job.skills_required.split(',').map((skill, index) => (
                      <span
                        key={index}
                        className="px-3 py-1 bg-gray-100 text-gray-800 rounded-full text-sm"
                      >
                        {skill.trim()}
                      </span>
                    ))}
                  </div>
                </div>
              </div>
            )}
          </div>

          {/* Sidebar */}
          <div className="space-y-6">
            {/* Company Info */}
            <div className="card">
              <div className="card-header">
                <h3 className="card-title">About {job.company_name}</h3>
              </div>
              <div className="card-content">
                {job.company_description ? (
                  <p className="text-gray-600">{job.company_description}</p>
                ) : (
                  <p className="text-gray-500 italic">No company description available</p>
                )}
              </div>
            </div>

            {/* Job Summary */}
            <div className="card">
              <div className="card-header">
                <h3 className="card-title">Job Summary</h3>
              </div>
              <div className="card-content">
                <div className="space-y-3">
                  <div className="flex justify-between">
                    <span className="text-gray-600">Job Type:</span>
                    <span className="font-medium">{job.job_type?.replace('_', ' ')}</span>
                  </div>
                  <div className="flex justify-between">
                    <span className="text-gray-600">Experience:</span>
                    <span className="font-medium">{job.experience_level}</span>
                  </div>
                  <div className="flex justify-between">
                    <span className="text-gray-600">Location:</span>
                    <span className="font-medium">{job.location}</span>
                  </div>
                  <div className="flex justify-between">
                    <span className="text-gray-600">Remote:</span>
                    <span className="font-medium">{job.remote_allowed ? 'Yes' : 'No'}</span>
                  </div>
                  <div className="flex justify-between">
                    <span className="text-gray-600">Posted:</span>
                    <span className="font-medium">{timeAgo(job.created_at)}</span>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>

      {/* Application Modal */}
      {showApplicationModal && (
        <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center p-4 z-50">
          <div className="bg-white rounded-lg max-w-md w-full max-h-[90vh] overflow-y-auto">
            <div className="p-6">
              <h3 className="text-lg font-semibold text-gray-900 mb-4">
                Apply for {job.title}
              </h3>
              
              <form onSubmit={submitApplication}>
                <div className="space-y-4">
                  <div>
                    <label className="block text-sm font-medium text-gray-700 mb-2">
                      Cover Letter
                    </label>
                    <textarea
                      value={applicationData.cover_letter}
                      onChange={(e) => setApplicationData(prev => ({ ...prev, cover_letter: e.target.value }))}
                      rows={6}
                      className="input"
                      placeholder="Tell the employer why you're interested in this position..."
                      required
                    />
                  </div>
                  
                  <div>
                    <label className="block text-sm font-medium text-gray-700 mb-2">
                      Resume (Optional)
                    </label>
                    <input
                      type="file"
                      accept=".pdf,.doc,.docx"
                      onChange={(e) => setApplicationData(prev => ({ ...prev, resume: e.target.files[0] }))}
                      className="input"
                    />
                    <p className="text-xs text-gray-500 mt-1">
                      Supported formats: PDF, DOC, DOCX
                    </p>
                  </div>
                </div>
                
                <div className="flex justify-end space-x-3 mt-6">
                  <button
                    type="button"
                    onClick={() => setShowApplicationModal(false)}
                    className="btn-secondary"
                  >
                    Cancel
                  </button>
                  <button
                    type="submit"
                    disabled={applying}
                    className="btn-primary flex items-center"
                  >
                    {applying ? (
                      <>
                        <LoadingSpinner size="sm" className="mr-2" />
                        Submitting...
                      </>
                    ) : (
                      'Submit Application'
                    )}
                  </button>
                </div>
              </form>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};

export default JobDetail;
