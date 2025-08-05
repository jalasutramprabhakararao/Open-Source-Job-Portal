import React, { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { Briefcase, Users, FileText, Plus, Clock } from 'lucide-react';
import axios from 'axios';
import { toast } from 'react-toastify';

const EmployerDashboard = () => {
  const [loading, setLoading] = useState(true);
  const [stats, setStats] = useState({
    totalJobs: 0,
    activeJobs: 0,
    totalApplications: 0,
    pendingApplications: 0
  });

  useEffect(() => {
    const fetchDashboardData = async () => {
      try {
        setLoading(true);
        const [statsRes] = await Promise.all([
          axios.get('/employer/dashboard-stats/')
        ]);
        setStats(statsRes.data);
      } catch (error) {
        console.error('Error:', error);
        toast.error('Failed to load dashboard data');
      } finally {
        setLoading(false);
      }
    };
    fetchDashboardData();
  }, []);

  if (loading) {
    return <div className="flex justify-center items-center h-64">Loading...</div>;
  }

  return (
    <div className="min-h-screen bg-gray-50 py-8 px-4">
      <div className="max-w-7xl mx-auto">
        <div className="mb-8">
          <h1 className="text-3xl font-bold text-gray-900">Employer Dashboard</h1>
        </div>

        <div className="grid grid-cols-1 gap-5 sm:grid-cols-2 lg:grid-cols-4 mb-8">
          <DashboardCard 
            title="Total Jobs" 
            value={stats.totalJobs} 
            icon={<Briefcase className="h-6 w-6 text-white" />} 
            color="indigo"
          />
          <DashboardCard 
            title="Active Jobs" 
            value={stats.activeJobs} 
            icon={<CheckCircle className="h-6 w-6 text-white" />} 
            color="green"
          />
          <DashboardCard 
            title="Total Applications" 
            value={stats.totalApplications} 
            icon={<Users className="h-6 w-6 text-white" />} 
            color="blue"
          />
          <DashboardCard 
            title="Pending Applications" 
            value={stats.pendingApplications} 
            icon={<Clock className="h-6 w-6 text-white" />} 
            color="yellow"
          />
        </div>

        <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
          <QuickActions />
        </div>
      </div>
    </div>
  );
};

const DashboardCard = ({ title, value, icon, color }) => {
  const colorMap = {
    indigo: 'bg-indigo-500',
    green: 'bg-green-500',
    blue: 'bg-blue-500',
    yellow: 'bg-yellow-500',
  };

  return (
    <div className="bg-white overflow-hidden shadow rounded-lg">
      <div className="px-4 py-5 sm:p-6">
        <div className="flex items-center">
          <div className={`flex-shrink-0 rounded-md p-3 ${colorMap[color]}`}>
            {icon}
          </div>
          <div className="ml-5">
            <dt className="text-sm font-medium text-gray-500 truncate">{title}</dt>
            <dd className="text-2xl font-semibold text-gray-900">{value}</dd>
          </div>
        </div>
      </div>
    </div>
  );
};

const QuickActions = () => (
  <div className="bg-white shadow rounded-lg">
    <div className="px-6 py-5 border-b border-gray-200">
      <h2 className="text-lg font-medium text-gray-900">Quick Actions</h2>
    </div>
    <div className="p-6">
      <div className="grid grid-cols-1 gap-4">
        <Link
          to="/create-job"
          className="flex items-center justify-between p-4 border border-gray-200 rounded-lg hover:bg-gray-50"
        >
          <div className="flex items-center">
            <Plus className="h-5 w-5 text-indigo-500 mr-3" />
            <span className="text-sm font-medium text-gray-900">Post a New Job</span>
          </div>
          <span className="text-gray-400">→</span>
        </Link>
        <Link
          to="/my-jobs"
          className="flex items-center justify-between p-4 border border-gray-200 rounded-lg hover:bg-gray-50"
        >
          <div className="flex items-center">
            <Briefcase className="h-5 w-5 text-blue-500 mr-3" />
            <span className="text-sm font-medium text-gray-900">View My Jobs</span>
          </div>
          <span className="text-gray-400">→</span>
        </Link>
        <Link
          to="/applications"
          className="flex items-center justify-between p-4 border border-gray-200 rounded-lg hover:bg-gray-50"
        >
          <div className="flex items-center">
            <FileText className="h-5 w-5 text-green-500 mr-3" />
            <span className="text-sm font-medium text-gray-900">View Applications</span>
          </div>
          <span className="text-gray-400">→</span>
        </Link>
      </div>
    </div>
  </div>
);

export default EmployerDashboard;
