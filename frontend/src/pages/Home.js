import React, { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { Search, Briefcase, Users, MapPin, TrendingUp } from 'lucide-react';
import axios from 'axios';

const Home = () => {
  const [searchTerm, setSearchTerm] = useState('');
  const [location, setLocation] = useState('');
  const [stats, setStats] = useState({
    total_jobs: 0,
    total_companies: 0,
    job_types: []
  });
  const [recentJobs, setRecentJobs] = useState([]);

  useEffect(() => {
    // Fetch job stats
    const fetchStats = async () => {
      try {
        const response = await axios.get('/jobs/stats/');
        setStats(response.data);
      } catch (error) {
        console.error('Error fetching stats:', error);
      }
    };

    // Fetch recent jobs
    const fetchRecentJobs = async () => {
      try {
        const response = await axios.get('/jobs/?page_size=6');
        setRecentJobs(response.data.results || []);
      } catch (error) {
        console.error('Error fetching recent jobs:', error);
      }
    };

    fetchStats();
    fetchRecentJobs();
  }, []);

  const handleSearch = (e) => {
    e.preventDefault();
    const params = new URLSearchParams();
    if (searchTerm) params.append('search', searchTerm);
    if (location) params.append('location', location);
    window.location.href = `/jobs?${params.toString()}`;
  };

  return (
    <div className="min-h-screen">
      {/* Hero Section */}
      <section className="bg-gradient-to-br from-primary-600 to-primary-800 text-white py-20">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="text-center">
            <h1 className="text-4xl md:text-6xl font-bold mb-6">
              Find Your Dream Job
            </h1>
            <p className="text-xl md:text-2xl mb-8 text-primary-100">
              Connect with top employers and discover opportunities that match your skills
            </p>

            {/* Search Form */}
            <form onSubmit={handleSearch} className="max-w-4xl mx-auto">
              <div className="bg-white rounded-lg p-2 shadow-lg flex flex-col md:flex-row gap-2">
                <div className="flex-1 flex items-center">
                  <Search className="h-5 w-5 text-gray-400 ml-3" />
                  <input
                    type="text"
                    placeholder="Job title, keywords, or company"
                    value={searchTerm}
                    onChange={(e) => setSearchTerm(e.target.value)}
                    className="flex-1 px-4 py-3 text-gray-900 placeholder-gray-500 focus:outline-none"
                  />
                </div>
                <div className="flex-1 flex items-center border-l border-gray-200">
                  <MapPin className="h-5 w-5 text-gray-400 ml-3" />
                  <input
                    type="text"
                    placeholder="Location"
                    value={location}
                    onChange={(e) => setLocation(e.target.value)}
                    className="flex-1 px-4 py-3 text-gray-900 placeholder-gray-500 focus:outline-none"
                  />
                </div>
                <button
                  type="submit"
                  className="bg-primary-600 hover:bg-primary-700 text-white px-8 py-3 rounded-md font-medium transition-colors"
                >
                  Search Jobs
                </button>
              </div>
            </form>
          </div>
        </div>
      </section>

      {/* Stats Section */}
      <section className="py-16 bg-white">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="grid grid-cols-1 md:grid-cols-3 gap-8 text-center">
            <div className="p-6">
              <div className="flex justify-center mb-4">
                <Briefcase className="h-12 w-12 text-primary-600" />
              </div>
              <h3 className="text-3xl font-bold text-gray-900 mb-2">
                {stats.total_jobs.toLocaleString()}
              </h3>
              <p className="text-gray-600">Active Job Listings</p>
            </div>
            <div className="p-6">
              <div className="flex justify-center mb-4">
                <Users className="h-12 w-12 text-primary-600" />
              </div>
              <h3 className="text-3xl font-bold text-gray-900 mb-2">
                {stats.total_companies.toLocaleString()}
              </h3>
              <p className="text-gray-600">Companies Hiring</p>
            </div>
            <div className="p-6">
              <div className="flex justify-center mb-4">
                <TrendingUp className="h-12 w-12 text-primary-600" />
              </div>
              <h3 className="text-3xl font-bold text-gray-900 mb-2">
                {stats.job_types.length}
              </h3>
              <p className="text-gray-600">Job Categories</p>
            </div>
          </div>
        </div>
      </section>

      {/* Recent Jobs Section */}
      <section className="py-16 bg-gray-50">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="text-center mb-12">
            <h2 className="text-3xl font-bold text-gray-900 mb-4">
              Latest Job Opportunities
            </h2>
            <p className="text-gray-600 max-w-2xl mx-auto">
              Discover the newest job postings from top companies looking for talented professionals
            </p>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6 mb-8">
            {recentJobs.map((job) => (
              <div key={job.id} className="card hover:shadow-lg transition-shadow">
                <div className="card-content">
                  <div className="flex items-start justify-between mb-4">
                    <div className="flex-1">
                      <h3 className="font-semibold text-lg text-gray-900 mb-2">
                        {job.title}
                      </h3>
                      <p className="text-gray-600 mb-2">{job.company_name}</p>
                      <div className="flex items-center text-sm text-gray-500 mb-2">
                        <MapPin className="h-4 w-4 mr-1" />
                        {job.location}
                        {job.remote_allowed && (
                          <span className="ml-2 px-2 py-1 bg-green-100 text-green-800 rounded-full text-xs">
                            Remote
                          </span>
                        )}
                      </div>
                    </div>
                  </div>
                  
                  <div className="flex items-center justify-between">
                    <div className="flex flex-wrap gap-2">
                      <span className="px-2 py-1 bg-primary-100 text-primary-800 rounded-full text-xs">
                        {job.job_type?.replace('_', ' ')}
                      </span>
                      <span className="px-2 py-1 bg-gray-100 text-gray-800 rounded-full text-xs">
                        {job.experience_level}
                      </span>
                    </div>
                    <Link
                      to={`/jobs/${job.id}`}
                      className="text-primary-600 hover:text-primary-700 font-medium text-sm"
                    >
                      View Details
                    </Link>
                  </div>
                </div>
              </div>
            ))}
          </div>

          <div className="text-center">
            <Link to="/jobs" className="btn-primary">
              View All Jobs
            </Link>
          </div>
        </div>
      </section>

      {/* CTA Section */}
      <section className="py-16 bg-primary-600">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 text-center">
          <h2 className="text-3xl font-bold text-white mb-4">
            Ready to Get Started?
          </h2>
          <p className="text-primary-100 mb-8 max-w-2xl mx-auto">
            Whether you're looking for your next opportunity or searching for the perfect candidate,
            we're here to help you succeed.
          </p>
          <div className="flex flex-col sm:flex-row gap-4 justify-center">
            <Link to="/register?type=job_seeker" className="bg-white text-primary-600 hover:bg-gray-100 px-8 py-3 rounded-md font-medium transition-colors">
              Find Jobs
            </Link>
            <Link to="/register?type=employer" className="bg-primary-700 hover:bg-primary-800 text-white px-8 py-3 rounded-md font-medium transition-colors">
              Post Jobs
            </Link>
          </div>
        </div>
      </section>
    </div>
  );
};

export default Home;
