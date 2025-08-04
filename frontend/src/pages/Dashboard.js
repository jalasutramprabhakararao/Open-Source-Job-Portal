import React, { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { useAuth } from '../contexts/AuthContext';
import { 
  Briefcase, 
  Users, 
  FileText, 
  TrendingUp, 
  Clock, 
  CheckCircle, 
  XCircle,
  Plus,
  Eye
} from 'lucide-react';
import axios from 'axios';
import LoadingSpinner from '../components/common/LoadingSpinner';

const Dashboard = () => {
  const { user, isEmployer, isJobSeeker } = useAuth();
  const [stats, setStats] = useState({});
  const [recentActivity, setRecentActivity] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchDashboardData();
  }, []);

  const fetchDashboardData = async () => {
    try {
      if (isEmployer) {
        // Fetch employer stats and recent jobs
        const [statsRes, jobsRes] = await Promise.all([
          axios.get('/applications/stats/'),
          axios.get('/jobs/my-jobs/?page_size=5')
        ]);
        setStats(statsRes.data);
        setRecentActivity(jobsRes.data.results || []);
      } else {
        // Fetch job seeker stats and recent applications
        const [statsRes, applicationsRes] = await Promise.all([
          axios.get('/applications/stats/'),
          axios.get('/applications/my-applications/?page_size=5')
        ]);
        setStats(statsRes.data);
        setRecentActivity(applicationsRes.data.results || []);
      }
    } catch (error) {
      console.error('Error fetching dashboard data:', error);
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
      active: 'text-green-600 bg-green-100',
      closed: 'text-gray-600 bg-gray-100',
      filled: 'text-blue-600 bg-blue-100'
    };
    return colors[status] || 'text-gray-600 bg-gray-100';
  };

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
        {/* Header */}
        <div className="mb-8">
          <h1 className="text-3xl font-bold text-gray-900">
            Welcome back, {user.first_name || user.username}!
          </h1>
          <p className="text-gray-600 mt-2">
            {isEmployer 
              ? "Manage your job postings and track applications" 
              : "Track your job applications and discover new opportunities"
            }
          </p>
        </div>

        {/* Stats Cards */}
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
          {isEmployer ? (
            <>
              <div className="card">
                <div className="card-content">
                  <div className="flex items-center">
                    <div className="p-2 bg-primary-100 rounded-lg">
                      <Briefcase className="h-6 w-6 text-primary-600" />
                    </div>
                    <div className="ml-4">
                      <p className="text-sm font-medium text-gray-600">Active Jobs</p>
                      <p className="text-2xl font-bold text-gray-900">
                        {stats.total_applications || 0}
                      </p>
                    </div>
                  </div>
                </div>
              </div>
              <div className="card">
                <div className="card-content">
                  <div className="flex items-center">
                    <div className="p-2 bg-blue-100 rounded-lg">
                      <Users className="h-6 w-6 text-blue-600" />
                    </div>
                    <div className="ml-4">
                      <p className="text-sm font-medium text-gray-600">Total Applications</p>
                      <p className="text-2xl font-bold text-gray-900">
                        {stats.total_applications || 0}
                      </p>
                    </div>
                  </div>
                </div>
              </div>
              <div className="card">
                <div className="card-content">
                  <div className="flex items-center">
                    <div className="p-2 bg-green-100 rounded-lg">
                      <CheckCircle className="h-6 w-6 text-green-600" />
                    </div>
                    <div className="ml-4">
                      <p className="text-sm font-medium text-gray-600">Accepted</p>
                      <p className="text-2xl font-bold text-gray-900">
                        {stats.accepted || 0}
                      </p>
                    </div>
                  </div>
                </div>
              </div>
              <div className="card">
                <div className="card-content">
                  <div className="flex items-center">
                    <div className="p-2 bg-yellow-100 rounded-lg">
                      <Clock className="h-6 w-6 text-yellow-600" />
                    </div>
                    <div className="ml-4">
                      <p className="text-sm font-medium text-gray-600">Pending Review</p>
                      <p className="text-2xl font-bold text-gray-900">
                        {stats.pending || 0}
                      </p>
                    </div>
                  </div>
                </div>
              </div>
            </>
          ) : (
            <>
              <div className="card">
                <div className="card-content">
                  <div className="flex items-center">
                    <div className="p-2 bg-primary-100 rounded-lg">
                      <FileText className="h-6 w-6 text-primary-600" />
                    </div>
                    <div className="ml-4">
                      <p className="text-sm font-medium text-gray-600">Applications</p>
                      <p className="text-2xl font-bold text-gray-900">
                        {stats.total_applications || 0}
                      </p>
                    </div>
                  </div>
                </div>
              </div>
              <div className="card">
                <div className="card-content">
                  <div className="flex items-center">
                    <div className="p-2 bg-yellow-100 rounded-lg">
                      <Clock className="h-6 w-6 text-yellow-600" />
                    </div>
                    <div className="ml-4">
                      <p className="text-sm font-medium text-gray-600">Pending</p>
                      <p className="text-2xl font-bold text-gray-900">
                        {stats.pending || 0}
                      </p>
                    </div>
                  </div>
                </div>
              </div>
              <div className="card">
                <div className="card-content">
                  <div className="flex items-center">
                    <div className="p-2 bg-green-100 rounded-lg">
                      <CheckCircle className="h-6 w-6 text-green-600" />
                    </div>
                    <div className="ml-4">
                      <p className="text-sm font-medium text-gray-600">Accepted</p>
                      <p className="text-2xl font-bold text-gray-900">
                        {stats.accepted || 0}
                      </p>
                    </div>
                  </div>
                </div>
              </div>
              <div className="card">
                <div className="card-content">
                  <div className="flex items-center">
                    <div className="p-2 bg-blue-100 rounded-lg">
                      <TrendingUp className="h-6 w-6 text-blue-600" />
                    </div>
                    <div className="ml-4">
                      <p className="text-sm font-medium text-gray-600">Interviewed</p>
                      <p className="text-2xl font-bold text-gray-900">
                        {stats.interviewed || 0}
                      </p>
                    </div>
                  </div>
                </div>
              </div>
            </>
          )}
        </div>

        {/* Quick Actions */}
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-8 mb-8">
          <div className="lg:col-span-2">
            <div className="card">
              <div className="card-header">
                <div className="flex items-center justify-between">
                  <h3 className="card-title">
                    {isEmployer ? 'Recent Job Postings' : 'Recent Applications'}
                  </h3>
                  <Link
                    to={isEmployer ? '/my-jobs' : '/my-applications'}
                    className="text-primary-600 hover:text-primary-700 text-sm font-medium"
                  >
                    View All
                  </Link>
                </div>
              </div>
              <div className="card-content">
                {recentActivity.length > 0 ? (
                  <div className="space-y-4">
                    {recentActivity.map((item, index) => (
                      <div key={index} className="flex items-center justify-between p-4 bg-gray-50 rounded-lg">
                        <div className="flex-1">
                          <h4 className="font-medium text-gray-900">
                            {isEmployer ? item.title : item.job_title}
                          </h4>
                          <p className="text-sm text-gray-600">
                            {isEmployer ? `${item.applications_count || 0} applications` : item.company_name}
                          </p>
                          <p className="text-xs text-gray-500">
                            {isEmployer ? 'Posted' : 'Applied'} {new Date(isEmployer ? item.created_at : item.applied_at).toLocaleDateString()}
                          </p>
                        </div>
                        <div className="flex items-center space-x-2">
                          <span className={`px-2 py-1 rounded-full text-xs font-medium ${getStatusColor(item.status)}`}>
                            {item.status}
                          </span>
                          <Link
                            to={isEmployer ? `/jobs/${item.id}` : `/jobs/${item.job}`}
                            className="text-primary-600 hover:text-primary-700"
                          >
                            <Eye className="h-4 w-4" />
                          </Link>
                        </div>
                      </div>
                    ))}
                  </div>
                ) : (
                  <div className="text-center py-8">
                    <FileText className="h-12 w-12 text-gray-400 mx-auto mb-4" />
                    <p className="text-gray-600">
                      {isEmployer 
                        ? "You haven't posted any jobs yet" 
                        : "You haven't applied to any jobs yet"
                      }
                    </p>
                    <Link
                      to={isEmployer ? '/create-job' : '/jobs'}
                      className="btn-primary mt-4"
                    >
                      {isEmployer ? 'Post Your First Job' : 'Browse Jobs'}
                    </Link>
                  </div>
                )}
              </div>
            </div>
          </div>

          <div>
            <div className="card">
              <div className="card-header">
                <h3 className="card-title">Quick Actions</h3>
              </div>
              <div className="card-content">
                <div className="space-y-3">
                  {isEmployer ? (
                    <>
                      <Link to="/create-job" className="flex items-center p-3 bg-primary-50 rounded-lg hover:bg-primary-100 transition-colors">
                        <Plus className="h-5 w-5 text-primary-600 mr-3" />
                        <span className="font-medium text-primary-700">Post New Job</span>
                      </Link>
                      <Link to="/my-jobs" className="flex items-center p-3 bg-gray-50 rounded-lg hover:bg-gray-100 transition-colors">
                        <Briefcase className="h-5 w-5 text-gray-600 mr-3" />
                        <span className="font-medium text-gray-700">Manage Jobs</span>
                      </Link>
                      <Link to="/profile" className="flex items-center p-3 bg-gray-50 rounded-lg hover:bg-gray-100 transition-colors">
                        <Users className="h-5 w-5 text-gray-600 mr-3" />
                        <span className="font-medium text-gray-700">Company Profile</span>
                      </Link>
                    </>
                  ) : (
                    <>
                      <Link to="/jobs" className="flex items-center p-3 bg-primary-50 rounded-lg hover:bg-primary-100 transition-colors">
                        <Briefcase className="h-5 w-5 text-primary-600 mr-3" />
                        <span className="font-medium text-primary-700">Browse Jobs</span>
                      </Link>
                      <Link to="/my-applications" className="flex items-center p-3 bg-gray-50 rounded-lg hover:bg-gray-100 transition-colors">
                        <FileText className="h-5 w-5 text-gray-600 mr-3" />
                        <span className="font-medium text-gray-700">My Applications</span>
                      </Link>
                      <Link to="/profile" className="flex items-center p-3 bg-gray-50 rounded-lg hover:bg-gray-100 transition-colors">
                        <Users className="h-5 w-5 text-gray-600 mr-3" />
                        <span className="font-medium text-gray-700">Update Profile</span>
                      </Link>
                    </>
                  )}
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Dashboard;
