import React, { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { useAuth } from '../contexts/AuthContext';
import { Plus, Save } from 'lucide-react';
import axios from 'axios';
import { toast } from 'react-toastify';
import LoadingSpinner from '../components/common/LoadingSpinner';

// Helper function to get CSRF token from cookies
const getCookie = (name) => {
  let cookieValue = null;
  if (document.cookie && document.cookie !== '') {
    const cookies = document.cookie.split(';');
    for (let i = 0; i < cookies.length; i++) {
      const cookie = cookies[i].trim();
      if (cookie.substring(0, name.length + 1) === (name + '=')) {
        cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
        break;
      }
    }
  }
  return cookieValue;
};

const CreateJob = () => {
  const { user } = useAuth();
  const navigate = useNavigate();
  const [loading, setLoading] = useState(false);
  const [categories, setCategories] = useState([]);
  const [formData, setFormData] = useState({
    title: '',
    description: '',
    requirements: '',
    responsibilities: '',
    category: '',
    job_type: 'full_time',
    experience_level: 'entry',
    location: '',
    remote_allowed: false,
    salary_min: '',
    salary_max: '',
    currency: 'USD',
    skills_required: '',
    application_deadline: ''
  });

  useEffect(() => {
    fetchCategories();
  }, []);

  const fetchCategories = async () => {
    try {
      const response = await axios.get('/jobs/categories/');
      setCategories(response.data);
    } catch (error) {
      console.error('Error fetching categories:', error);
    }
  };

  const handleChange = (e) => {
    const { name, value, type, checked } = e.target;
    setFormData(prev => ({
      ...prev,
      [name]: type === 'checkbox' ? checked : value
    }));
  };

  const [errors, setErrors] = useState({});

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setErrors({});

    try {
      const submitData = { 
        ...formData,
        // Convert empty strings to null for optional fields
        salary_min: formData.salary_min || null,
        salary_max: formData.salary_max || null,
        category: formData.category || null,
        application_deadline: formData.application_deadline || null,
        skills_required: formData.skills_required.split(',').map(skill => skill.trim()).filter(Boolean)
      };

      const response = await axios.post('/api/jobs/', submitData, {
        headers: {
          'Content-Type': 'application/json',
          'X-CSRFToken': getCookie('csrftoken')
        }
      });
      
      toast.success('Job posted successfully!');
      navigate(`/jobs/${response.data.id}`);
    } catch (error) {
      console.error('Error creating job:', error.response?.data);
      
      // Handle validation errors
      if (error.response?.status === 400) {
        // Field-specific validation errors
        if (error.response.data) {
          setErrors(error.response.data);
          // Show the first error message
          const firstError = Object.values(error.response.data)[0];
          if (Array.isArray(firstError)) {
            toast.error(firstError[0]);
          } else if (typeof firstError === 'string') {
            toast.error(firstError);
          } else if (firstError.message) {
            toast.error(firstError.message);
          } else {
            toast.error('Please correct the errors in the form');
          }
        } else {
          toast.error('Invalid form data. Please check your inputs.');
        }
      } else if (error.response?.status === 403) {
        // Permission denied - likely missing employer profile
        const errorData = error.response.data;
        if (errorData.profile_url) {
          // Redirect to profile completion if needed
          navigate(errorData.profile_url);
        }
        toast.error(errorData.message || 'You need to complete your employer profile first');
      } else if (error.response?.status === 401) {
        // Not authenticated
        toast.error('Please log in to post a job');
        navigate('/login', { state: { from: '/create-job' } });
      } else {
        // Other errors
        const message = error.response?.data?.detail || error.message || 'Failed to create job posting';
        toast.error(message);
      }
    } finally {
      setLoading(false);
    }
  };

  const jobTypes = [
    { value: 'full_time', label: 'Full Time' },
    { value: 'part_time', label: 'Part Time' },
    { value: 'contract', label: 'Contract' },
    { value: 'internship', label: 'Internship' },
    { value: 'freelance', label: 'Freelance' }
  ];

  const experienceLevels = [
    { value: 'entry', label: 'Entry Level' },
    { value: 'mid', label: 'Mid Level' },
    { value: 'senior', label: 'Senior Level' },
    { value: 'executive', label: 'Executive' }
  ];

  return (
    <div className="min-h-screen bg-gray-50">
      <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <div className="mb-8">
          <h1 className="text-3xl font-bold text-gray-900">Post a New Job</h1>
          <p className="text-gray-600 mt-2">
            Create a detailed job posting to attract the best candidates
          </p>
        </div>

        <form onSubmit={handleSubmit} className="space-y-8">
          {/* Basic Information */}
          <div className="card">
            <div className="card-header">
              <h2 className="card-title">Job Details</h2>
            </div>
            <div className="card-content">
              <div className="space-y-6">
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-2">
                    Job Title *
                  </label>
                  <input
                    type="text"
                    name="title"
                    value={formData.title}
                    onChange={handleChange}
                    className={`input ${errors.title ? 'border-red-500' : ''}`}
                    required
                    placeholder="e.g. Senior Software Engineer"
                  />
                  {errors.title && (
                    <p className="mt-1 text-sm text-red-600">
                      {Array.isArray(errors.title) ? errors.title[0] : errors.title}
                    </p>
                  )}
                </div>

                <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                  <div>
                    <label className="block text-sm font-medium text-gray-700 mb-2">
                      Job Type *
                    </label>
                    <select
                      name="job_type"
                      value={formData.job_type}
                      onChange={handleChange}
                      className={`input ${errors.job_type ? 'border-red-500' : ''}`}
                      required
                    >
                      {jobTypes.map(type => (
                        <option key={type.value} value={type.value}>
                          {type.label}
                        </option>
                      ))}
                    </select>
                    {errors.job_type && (
                      <p className="mt-1 text-sm text-red-600">
                        {Array.isArray(errors.job_type) ? errors.job_type[0] : errors.job_type}
                      </p>
                    )}
                  </div>
                  <div>
                    <label className="block text-sm font-medium text-gray-700 mb-2">
                      Experience Level *
                    </label>
                    <select
                      name="experience_level"
                      value={formData.experience_level}
                      onChange={handleChange}
                      className={`input ${errors.experience_level ? 'border-red-500' : ''}`}
                      required
                    >
                      {experienceLevels.map(level => (
                        <option key={level.value} value={level.value}>
                          {level.label}
                        </option>
                      ))}
                    </select>
                    {errors.experience_level && (
                      <p className="mt-1 text-sm text-red-600">
                        {Array.isArray(errors.experience_level) ? errors.experience_level[0] : errors.experience_level}
                      </p>
                    )}
                  </div>
                </div>

                <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                  <div>
                    <label className="block text-sm font-medium text-gray-700 mb-2">
                      Location *
                    </label>
                    <input
                      type="text"
                      name="location"
                      value={formData.location}
                      onChange={handleChange}
                      className={`input ${errors.location ? 'border-red-500' : ''}`}
                      required
                      placeholder="City, State/Country"
                    />
                    {errors.location && (
                      <p className="mt-1 text-sm text-red-600">
                        {Array.isArray(errors.location) ? errors.location[0] : errors.location}
                      </p>
                    )}
                  </div>
                  <div>
                    <label className="block text-sm font-medium text-gray-700 mb-2">
                      Category
                    </label>
                    <select
                      name="category"
                      value={formData.category}
                      onChange={handleChange}
                      className={`input ${errors.category ? 'border-red-500' : ''}`}
                    >
                      <option value="">Select a category</option>
                      {categories.map(category => (
                        <option key={category.id} value={category.id}>
                          {category.name}
                        </option>
                      ))}
                    </select>
                    {errors.category && (
                      <p className="mt-1 text-sm text-red-600">
                        {Array.isArray(errors.category) ? errors.category[0] : errors.category}
                      </p>
                    )}
                  </div>
                </div>

                <div className="flex items-center">
                  <input
                    type="checkbox"
                    name="remote_allowed"
                    checked={formData.remote_allowed}
                    onChange={handleChange}
                    className="h-4 w-4 text-primary-600 focus:ring-primary-500 border-gray-300 rounded"
                  />
                  <label className="ml-2 block text-sm text-gray-900">
                    Remote work allowed
                  </label>
                  {errors.remote_allowed && (
                    <p className="ml-2 mt-1 text-sm text-red-600">
                      {Array.isArray(errors.remote_allowed) ? errors.remote_allowed[0] : errors.remote_allowed}
                    </p>
                  )}
                </div>
              </div>
            </div>
          </div>

          {/* Job Description */}
          <div className="card">
            <div className="card-header">
              <h2 className="card-title">Job Description</h2>
            </div>
            <div className="card-content">
              <div className="space-y-6">
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-2">
                    Job Description *
                  </label>
                  <textarea
                    name="description"
                    value={formData.description}
                    onChange={handleChange}
                    rows={6}
                    className={`input ${errors.description ? 'border-red-500' : ''}`}
                    required
                    placeholder="Provide a detailed description of the role, company culture, and what makes this opportunity exciting..."
                  />
                  {errors.description && (
                    <p className="mt-1 text-sm text-red-600">
                      {Array.isArray(errors.description) ? errors.description[0] : errors.description}
                    </p>
                  )}
                </div>

                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-2">
                    Requirements *
                  </label>
                  <textarea
                    name="requirements"
                    value={formData.requirements}
                    onChange={handleChange}
                    rows={4}
                    className={`input ${errors.requirements ? 'border-red-500' : ''}`}
                    required
                    placeholder="List the required qualifications, skills, and experience..."
                  />
                  {errors.requirements && (
                    <p className="mt-1 text-sm text-red-600">
                      {Array.isArray(errors.requirements) ? errors.requirements[0] : errors.requirements}
                    </p>
                  )}
                </div>

                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-2">
                    Responsibilities *
                  </label>
                  <textarea
                    name="responsibilities"
                    value={formData.responsibilities}
                    onChange={handleChange}
                    rows={4}
                    className={`input ${errors.responsibilities ? 'border-red-500' : ''}`}
                    required
                    placeholder="Describe the key responsibilities and day-to-day tasks..."
                  />
                  {errors.responsibilities && (
                    <p className="mt-1 text-sm text-red-600">
                      {Array.isArray(errors.responsibilities) ? errors.responsibilities[0] : errors.responsibilities}
                    </p>
                  )}
                </div>

                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-2">
                    Required Skills *
                  </label>
                  <input
                    type="text"
                    name="skills_required"
                    value={formData.skills_required}
                    onChange={handleChange}
                    className={`input ${errors.skills_required ? 'border-red-500' : ''}`}
                    required
                    placeholder="JavaScript, React, Python, etc. (comma-separated)"
                  />
                  {errors.skills_required && (
                    <p className="mt-1 text-sm text-red-600">
                      {Array.isArray(errors.skills_required) ? errors.skills_required[0] : errors.skills_required}
                    </p>
                  )}
                </div>
              </div>
            </div>
          </div>

          {/* Compensation & Timeline */}
          <div className="card">
            <div className="card-header">
              <h2 className="card-title">Compensation & Timeline</h2>
            </div>
            <div className="card-content">
              <div className="space-y-6">
                <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
                  <div>
                    <label className="block text-sm font-medium text-gray-700 mb-2">
                      Minimum Salary
                    </label>
                    <input
                      type="number"
                      name="salary_min"
                      value={formData.salary_min}
                      onChange={handleChange}
                      className="input"
                      placeholder="50000"
                      min="0"
                    />
                  </div>
                  <div>
                    <label className="block text-sm font-medium text-gray-700 mb-2">
                      Maximum Salary
                    </label>
                    <input
                      type="number"
                      name="salary_max"
                      value={formData.salary_max}
                      onChange={handleChange}
                      className="input"
                      placeholder="80000"
                      min="0"
                    />
                  </div>
                  <div>
                    <label className="block text-sm font-medium text-gray-700 mb-2">
                      Currency
                    </label>
                    <select
                      name="currency"
                      value={formData.currency}
                      onChange={handleChange}
                      className="input"
                    >
                      <option value="USD">USD</option>
                      <option value="EUR">EUR</option>
                      <option value="GBP">GBP</option>
                      <option value="CAD">CAD</option>
                      <option value="AUD">AUD</option>
                      <option value="INR">INR</option>
                    </select>
                  </div>
                </div>

                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-2">
                    Application Deadline
                  </label>
                  <input
                    type="datetime-local"
                    name="application_deadline"
                    value={formData.application_deadline}
                    onChange={handleChange}
                    className="input"
                  />
                  <p className="text-xs text-gray-500 mt-1">
                    Leave empty for no deadline
                  </p>
                </div>
              </div>
            </div>
          </div>

          {/* Submit Button */}
          <div className="flex justify-end space-x-4">
            <button
              type="button"
              onClick={() => navigate('/dashboard')}
              className="btn-secondary"
            >
              Cancel
            </button>
            <button
              type="submit"
              disabled={loading}
              className="btn-primary flex items-center"
            >
              {loading ? (
                <>
                  <LoadingSpinner size="sm" className="mr-2" />
                  Posting Job...
                </>
              ) : (
                <>
                  <Plus className="h-4 w-4 mr-2" />
                  Post Job
                </>
              )}
            </button>
          </div>
        </form>
      </div>
    </div>
  );
};

export default CreateJob;
