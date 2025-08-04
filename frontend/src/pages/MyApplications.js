import React, { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { Eye, Calendar, MapPin, Building, FileText } from 'lucide-react';
import axios from 'axios';
import { toast } from 'react-toastify';
import LoadingSpinner from '../components/common/LoadingSpinner';

const MyApplications = () => {
  const [applications, setApplications] = useState([]);
  const [loading, setLoading] = useState(true);
  const [filter, setFilter] = useState('all');

  useEffect(() => {
    fetchMyApplications();
  }, []);

  const fetchMyApplications = async () => {
    try {
      const response = await axios.get('/applications/my-applications/');
      setApplications(response.data.results || []);
    } catch (error) {
      console.error('Error fetching applications:', error);
      toast.error('Failed to load your applications');
    } finally {
      setLoading(false);
    }
  };

  const getStatusColor = (status) => {
    const colors = {
      pending: 'text-yellow-600 bg-yellow-100',
      reviewed: 'text-blue-600 bg-blue-100',
      shortlisted: 'text-purple-600 bg-purple-100',
      interviewed: 'text-indigo-600 bg-indigo-100',
      accepted: 'text-green-600 bg-green-100',
      rejected: 'text-red-600 bg-red-100',
      withdrawn: 'text-gray-600 bg-gray-100'
    };
    return colors[status] || 'text-gray-600 bg-gray-100';
  };

  const getStatusIcon = (status) => {
    switch (status) {
      case 'accepted':
        return '✓';
      case 'rejected':
        return '✗';
      case 'interviewed':
        return '🎤';
      case 'shortlisted':
        return '⭐';
      case 'reviewed':
        return '👀';
      default:
        return '⏳';
    }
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

  const filteredApplications = applications.filter(app => {
    if (filter === 'all') return true;
    return app.status === filter;
  });

  const statusCounts = applications.reduce((acc, app) => {
    acc[app.status] = (acc[app.status] || 0) + 1;
    return acc;
  }, {});

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <LoadingSpinner size="lg" />
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-50">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <div className="mb-8">
          <h1 className="text-3xl font-bold text-gray-900">My Applications</h1>
          <p className="text-gray-600 mt-2">
            Track the status of your job applications
          </p>
        </div>

        {/* Status Filter */}
        <div className="mb-6">
          <div className="flex flex-wrap gap-2">
            <button
              onClick={() => setFilter('all')}
              className={`px-4 py-2 rounded-full text-sm font-medium transition-colors ${
                filter === 'all'
                  ? 'bg-primary-600 text-white'
                  : 'bg-white text-gray-700 hover:bg-gray-50 border border-gray-300'
              }`}
            >
              All ({applications.length})
            </button>
            {Object.entries(statusCounts).map(([status, count]) => (
              <button
                key={status}
                onClick={() => setFilter(status)}
                className={`px-4 py-2 rounded-full text-sm font-medium transition-colors ${
                  filter === status
                    ? 'bg-primary-600 text-white'
                    : 'bg-white text-gray-700 hover:bg-gray-50 border border-gray-300'
                }`}
              >
                {getStatusIcon(status)} {status} ({count})
              </button>
            ))}
          </div>
        </div>

        {filteredApplications.length === 0 ? (
          <div className="text-center py-12">
            <div className="card max-w-md mx-auto">
              <div className="card-content">
                <FileText className="h-12 w-12 text-gray-400 mx-auto mb-4" />
                <h3 className="text-lg font-medium text-gray-900 mb-2">
                  {filter === 'all' ? 'No applications yet' : `No ${filter} applications`}
                </h3>
                <p className="text-gray-600 mb-6">
                  {filter === 'all' 
                    ? "Start applying to jobs that match your skills and interests."
                    : `You don't have any applications with ${filter} status.`
                  }
                </p>
                <Link to="/jobs" className="btn-primary">
                  Browse Jobs
                </Link>
              </div>
            </div>
          </div>
        ) : (
          <div className="space-y-4">
            {filteredApplications.map((application) => (
              <div key={application.id} className="card hover:shadow-lg transition-shadow">
                <div className="card-content">
                  <div className="flex justify-between items-start">
                    <div className="flex-1">
                      <div className="flex items-start justify-between mb-3">
                        <div>
                          <h3 className="text-xl font-semibold text-gray-900 mb-1">
                            <Link 
                              to={`/jobs/${application.job}`}
                              className="hover:text-primary-600 transition-colors"
                            >
                              {application.job_title}
                            </Link>
                          </h3>
                          <div className="flex items-center text-gray-600 mb-2">
                            <Building className="h-4 w-4 mr-1" />
                            <span className="font-medium">{application.company_name}</span>
                          </div>
                          <div className="flex items-center text-gray-500 text-sm">
                            <MapPin className="h-4 w-4 mr-1" />
                            <span>{application.job_location}</span>
                            <span className="mx-2">•</span>
                            <span>{application.job_type?.replace('_', ' ')}</span>
                          </div>
                        </div>
                        <div className="text-right">
                          <span className={`px-3 py-1 rounded-full text-sm font-medium ${getStatusColor(application.status)}`}>
                            {getStatusIcon(application.status)} {application.status}
                          </span>
                        </div>
                      </div>

                      <div className="flex items-center justify-between">
                        <div className="flex items-center space-x-4 text-sm text-gray-500">
                          <div className="flex items-center">
                            <Calendar className="h-4 w-4 mr-1" />
                            <span>Applied {timeAgo(application.applied_at)}</span>
                          </div>
                          {application.updated_at !== application.applied_at && (
                            <div className="flex items-center">
                              <span>Updated {timeAgo(application.updated_at)}</span>
                            </div>
                          )}
                        </div>

                        <div className="flex items-center space-x-2">
                          <Link
                            to={`/jobs/${application.job}`}
                            className="p-2 text-gray-600 hover:text-primary-600 hover:bg-primary-50 rounded-md transition-colors"
                            title="View Job Details"
                          >
                            <Eye className="h-4 w-4" />
                          </Link>
                        </div>
                      </div>

                      {/* Application Progress */}
                      <div className="mt-4 p-3 bg-gray-50 rounded-lg">
                        <div className="flex items-center justify-between text-sm">
                          <span className="text-gray-600">Application Progress:</span>
                          <div className="flex items-center space-x-2">
                            {['pending', 'reviewed', 'shortlisted', 'interviewed', 'accepted'].map((step, index) => {
                              const isActive = ['pending', 'reviewed', 'shortlisted', 'interviewed', 'accepted'].indexOf(application.status) >= index;
                              const isCurrent = application.status === step;
                              
                              return (
                                <div key={step} className="flex items-center">
                                  <div className={`w-3 h-3 rounded-full ${
                                    isCurrent 
                                      ? 'bg-primary-600 ring-2 ring-primary-200' 
                                      : isActive 
                                        ? 'bg-green-500' 
                                        : 'bg-gray-300'
                                  }`} />
                                  {index < 4 && (
                                    <div className={`w-8 h-0.5 ${isActive ? 'bg-green-500' : 'bg-gray-300'}`} />
                                  )}
                                </div>
                              );
                            })}
                          </div>
                        </div>
                      </div>

                      {/* Cover Letter Preview */}
                      {application.cover_letter && (
                        <div className="mt-3 p-3 bg-blue-50 border border-blue-200 rounded-md">
                          <p className="text-sm text-blue-800 font-medium mb-1">Your Cover Letter:</p>
                          <p className="text-sm text-blue-700 line-clamp-2">
                            {application.cover_letter.length > 150 
                              ? `${application.cover_letter.substring(0, 150)}...` 
                              : application.cover_letter
                            }
                          </p>
                        </div>
                      )}
                    </div>
                  </div>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
};

export default MyApplications;
