import React, { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { useAuth } from '../../contexts/AuthContext';
import PasswordInput from '../common/PasswordInput';
import '../../styles/auth/Login.css';
import InfinityGlowBackground from '../../LandingPage/InfinityGlow';
import NavbarLanding from '../../LandingPage/NavbarLanding';

// Loading spinner component
const LoadingSpinner = () => (
  <div className="loading-spinner">
    <div className="spinner"></div>
  </div>
);

const Login = () => {
  const [formData, setFormData] = useState({
    username: '',
    password: ''
  });
  const [error, setError] = useState('');
  const [success, setSuccess] = useState('');
  const [loading, setLoading] = useState(false);
  
  const { login } = useAuth();
  const navigate = useNavigate();

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData(prev => ({
      ...prev,
      [name]: value
    }));
    // Clear error when user starts typing
    if (error) setError('');
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError('');
    setSuccess('');

    try {
      const result = await login(formData.username, formData.password);
      
      if (result.success) {
        setSuccess('Login successful! Redirecting...');
        setTimeout(() => {
          navigate('/dashboard/farm-information');
        }, 1000);
      } else {
        setError(result.error || 'Login failed');
      }
    } catch (err) {
      setError('An unexpected error occurred');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="dashboard-container-log">
      <NavbarLanding />
      <div className="infinity-glow-background">
      <InfinityGlowBackground/>
      </div>
      
      <div className="container-log">
        <div className="card-log">
          <div className="card-header-log">
            <div style={{ display: "inline-block", marginBottom: "1rem" }}>
              <div style={{ 
                fontSize: "48px", 
                color: "#22c55e",
                filter: "drop-shadow(0 4px 8px rgba(34, 197, 94, 0.3))"
              }}>
                🌾
              </div>
            </div>
            <h1 className="card-title-log">
              Welcome Back
            </h1>
            <p className="card-description-log">Sign in to access your farm management dashboard</p>
          </div>

          <div>
            {error && (
              <div className="alert-log alert-warning-log">
                {error}
              </div>
            )}

            {success && (
              <div className="alert-log alert-success-log">
                {success}
              </div>
            )}

            <div className="form-group-log">
              <label className="form-label-log">Username or Email</label>
              <input 
                className="form-input-log" 
                type="text" 
                name="username"
                placeholder="Enter your username or email" 
                value={formData.username}
                onChange={handleChange}
                disabled={loading}
              />
            </div>

            <div className="form-group-log">
              <label className="form-label-log">Password</label>
              <PasswordInput
                className="form-input-log"
                name="password"
                placeholder="Enter your password" 
                value={formData.password}
                onChange={handleChange}
                disabled={loading}
              />
            </div>

            <div style={{ textAlign: "right", fontSize: "0.875rem", marginBottom: "1.5rem" }}>
              <Link to="/forgot-password" style={{ color: "#22c55e", textDecoration: "none" }}>
                Forgot password?
              </Link>
            </div>

            <button 
              type="button"
              onClick={handleSubmit}
              className="btn-log btn-primary-log" 
              disabled={loading || !formData.username || !formData.password}
            >
              {loading ? (
                <>
                  <div className="spinner" style={{ 
                    width: "16px", 
                    height: "16px", 
                    border: "2px solid transparent", 
                    borderTop: "2px solid white", 
                    borderRadius: "50%", 
                    animation: "spin 1s linear infinite",
                    marginRight: "8px" 
                  }} />
                  Signing in...
                </>
              ) : (
                "Sign In"
              )}
            </button>
          </div>

          <div style={{ textAlign: "center", marginTop: "1.5rem", fontSize: "0.875rem" }}>
            Don't have an account?{" "}
            <Link to="/register" style={{ color: "#22c55e", fontWeight: "600", textDecoration: "none" }}>
              Sign up here
            </Link>
          </div>

          <div className="demo-section">
            <p className="demo-title">Demo Accounts:</p>
            <p>Farmer: farmer@demo.com</p>
            <p>Admin: admin@demo.com</p>
            <p style={{ marginTop: "8px" }}>Password: any password</p>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Login;
