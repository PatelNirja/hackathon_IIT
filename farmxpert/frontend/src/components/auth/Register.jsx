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

const Register = () => {
  const [formData, setFormData] = useState({
    username: '',
    email: '',
    password: '',
    confirmPassword: '',
    full_name: '',
    phone: ''
  });
  const [error, setError] = useState('');
  const [success, setSuccess] = useState('');
  const [loading, setLoading] = useState(false);
  const [passwordStrength, setPasswordStrength] = useState('');
  
  const { register } = useAuth();
  const navigate = useNavigate();

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData(prev => ({
      ...prev,
      [name]: value
    }));
    
    // Clear error when user starts typing
    if (error) setError('');
    
    // Check password strength
    if (name === 'password') {
      checkPasswordStrength(value);
    }
  };

  const checkPasswordStrength = (password) => {
    if (password.length < 6) {
      setPasswordStrength('weak');
    } else if (password.length < 8) {
      setPasswordStrength('medium');
    } else {
      setPasswordStrength('strong');
    }
  };

  const validateForm = () => {
    if (formData.password !== formData.confirmPassword) {
      setError('Passwords do not match');
      return false;
    }
    
    if (formData.password.length < 6) {
      setError('Password must be at least 6 characters long');
      return false;
    }
    
    if (!formData.email.includes('@')) {
      setError('Please enter a valid email address');
      return false;
    }
    
    return true;
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError('');
    setSuccess('');

    if (!validateForm()) {
      setLoading(false);
      return;
    }

    try {
      const result = await register({
        username: formData.username,
        email: formData.email,
        password: formData.password,
        full_name: formData.full_name,
        phone: formData.phone
      });
      
      if (result.success) {
        setSuccess('Registration successful! Please sign in.');
        setTimeout(() => {
          navigate('/login');
        }, 2000);
      } else {
        setError(result.error || 'Registration failed');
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
              Create Account
            </h1>
            <p className="card-description-log">Join FarmXpert to manage your farm with AI assistance</p>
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
              <label className="form-label-log">Full Name</label>
              <input 
                className="form-input-log" 
                type="text" 
                name="full_name"
                placeholder="Enter your full name" 
                value={formData.full_name}
                onChange={handleChange}
                disabled={loading}
              />
            </div>

            <div className="form-group-log">
              <label className="form-label-log">Username</label>
              <input 
                className="form-input-log" 
                type="text" 
                name="username"
                placeholder="Choose a username" 
                value={formData.username}
                onChange={handleChange}
                disabled={loading}
              />
            </div>

            <div className="form-group-log">
              <label className="form-label-log">Email Address</label>
              <input 
                className="form-input-log" 
                type="email" 
                name="email"
                placeholder="Enter your email address" 
                value={formData.email}
                onChange={handleChange}
                disabled={loading}
              />
            </div>

            <div className="form-group-log">
              <label className="form-label-log">Phone Number (Optional)</label>
              <input 
                className="form-input-log" 
                type="tel" 
                name="phone"
                placeholder="Enter your phone number" 
                value={formData.phone}
                onChange={handleChange}
                disabled={loading}
              />
            </div>

            <div className="form-group-log">
              <label className="form-label-log">Password</label>
              <PasswordInput
                className="form-input-log"
                name="password"
                placeholder="Create a password" 
                value={formData.password}
                onChange={handleChange}
                disabled={loading}
              />
              {formData.password && (
                <div className={`password-strength ${passwordStrength}`} style={{
                  fontSize: "0.75rem",
                  marginTop: "4px",
                  color: passwordStrength === 'strong' ? '#22c55e' : passwordStrength === 'medium' ? '#f59e0b' : '#ef4444'
                }}>
                  Password strength: {passwordStrength}
                </div>
              )}
            </div>

            <div className="form-group-log">
              <label className="form-label-log">Confirm Password</label>
              <PasswordInput
                className="form-input-log"
                name="confirmPassword"
                placeholder="Confirm your password" 
                value={formData.confirmPassword}
                onChange={handleChange}
                disabled={loading}
              />
            </div>

            <button 
              type="button"
              onClick={handleSubmit}
              className="btn-log btn-primary-log" 
              disabled={loading || !formData.username || !formData.email || !formData.password || !formData.full_name}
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
                  Creating Account...
                </>
              ) : (
                "Create Account"
              )}
            </button>
          </div>

          <div style={{ textAlign: "center", marginTop: "1.5rem", fontSize: "0.875rem" }}>
            Already have an account?{" "}
            <Link to="/login" style={{ color: "#22c55e", fontWeight: "600", textDecoration: "none" }}>
              Sign in here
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

export default Register;
