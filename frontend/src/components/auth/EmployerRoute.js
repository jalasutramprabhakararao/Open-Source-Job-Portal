import React from 'react';
import { Navigate, useLocation } from 'react-router-dom';
import { useAuth } from '../../contexts/AuthContext';
import { toast } from 'react-toastify';

const EmployerRoute = ({ children }) => {
  const { isAuthenticated, isEmployer, loading } = useAuth();
  const location = useLocation();

  if (loading) {
    return (
      <div className="flex justify-center items-center min-h-screen">
        <div className="animate-spin rounded-full h-12 w-12 border-t-2 border-b-2 border-indigo-500"></div>
      </div>
    );
  }

  if (!isAuthenticated) {
    // Redirect to login page if not authenticated
    return <Navigate to="/login" state={{ from: location }} replace />;
  }

  if (!isEmployer) {
    // Show access denied if user is not an employer
    toast.error('Access denied. Employer account required.');
    return <Navigate to="/dashboard" replace />;
  }

  return children;
};

export default EmployerRoute;
