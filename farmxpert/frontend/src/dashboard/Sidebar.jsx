import React, { useState, useEffect } from 'react';
import { NavLink, useNavigate } from 'react-router-dom';
import { useAuth } from '../contexts/AuthContext';
import '../styles/Dashboard/Sidebar.css';

const Sidebar = ({ isOpen, onClose, onLogout }) => {
  const navigate = useNavigate();
  const { user } = useAuth();
  const [theme, setTheme] = useState(() => {
    // Get theme from localStorage or default to 'dark'
    return localStorage.getItem('theme') || 'dark';
  });
  const [expandedCategories, setExpandedCategories] = useState({
    crop_planning: true,
    farm_operations: false,
    analytics: false
  });
  const [isMobile, setIsMobile] = useState(window.innerWidth <= 768);
  const [animationKeys, setAnimationKeys] = useState({
    crop_planning: 0,
    farm_operations: 0,
    analytics: 0
  });
  const [showProfileMenu, setShowProfileMenu] = useState(false);

  useEffect(() => {
    const handleResize = () => {
      setIsMobile(window.innerWidth <= 768);
    };
    
    window.addEventListener('resize', handleResize);
    return () => window.removeEventListener('resize', handleResize);
  }, []);

  useEffect(() => {
    document.documentElement.setAttribute('data-theme', theme);
    localStorage.setItem('theme', theme);
  }, [theme]);

  // Close profile menu when clicking outside
  useEffect(() => {
    const handleClickOutside = (event) => {
      if (showProfileMenu && !event.target.closest('.sidebar-user-profile')) {
        setShowProfileMenu(false);
      }
    };

    if (showProfileMenu) {
      document.addEventListener('mousedown', handleClickOutside);
    }

    return () => {
      document.removeEventListener('mousedown', handleClickOutside);
    };
  }, [showProfileMenu]);

  const toggleTheme = () => {
    setTheme(prevTheme => prevTheme === 'dark' ? 'light' : 'dark');
  };

  const toggleCategory = (category) => {
    setExpandedCategories(prev => {
      const newState = { ...prev, [category]: !prev[category] };
      
      // Only increment animation key for the category being opened
      if (newState[category]) {
        setAnimationKeys(prevKeys => ({
          ...prevKeys,
          [category]: prevKeys[category] + 1
        }));
      }
      
      return newState;
    });
  };

  const handleNavigation = (path) => {
    navigate(path);
    if (isMobile && onClose) {
      onClose();
    }
  };

  const toggleProfileMenu = () => {
    setShowProfileMenu(!showProfileMenu);
  };

  return (
    <>
      {/* Mobile Overlay */}
      {isMobile && isOpen && <div className="sidebar-overlay" onClick={onClose}></div>}
      
      {/* Sidebar */}
      <div className={`sidebar ${isOpen ? 'sidebar-open' : ''}`}>
        {/* Header */}
        <div className="sidebar-header">
          <div className="logo-container">
            <div className="logo-icon">🌾</div>
            <div className="logo-text">
              <h1 className="logo-title">FarmXpert</h1>
              <p className="logo-tagline">AI-Powered Farming</p>
            </div>
          </div>
          
          {/* Mobile Close Button */}
          {isMobile && (
            <button className="close-btn" onClick={onClose}>
              <span className="close-icon">×</span>
            </button>
          )}
        </div>

        {/* Theme Toggle */}
        <div className="theme-toggle-container">
          <button 
            className={`theme-toggle ${theme === 'dark' ? 'dark-mode' : 'light-mode'}`}
            onClick={toggleTheme}
            title={`Switch to ${theme === 'dark' ? 'light' : 'dark'} theme`}
          >
            <div className="toggle-slider">
              <span className="toggle-icon">
                {theme === 'dark' ? '🌙' : '☀️'}
              </span>
            </div>
          </button>
          <span className="theme-label">{theme === 'dark' ? 'Dark' : 'Light'} Mode</span>
        </div>

        {/* Orchestrator Section */}
        {/* <div className="orchestrator-section">
          <div className="orchestrator-card" onClick={() => handleNavigation('/dashboard/orchestrator')}>
            <div className="orchestrator-icon">🎯</div>
            <div className="orchestrator-info">
              <h3>Farm Orchestrator</h3>
              <span className="status-indicator active">Active</span>
            </div>
            <div className="card-glow"></div>
          </div>
        </div> */}

        {/* Agent Categories */}
        <div className="agent-categories">
          {/* Crop Planning & Growth */}
          <div className="agent-category">
            <div 
              className="category-header" 
              onClick={() => toggleCategory('crop_planning')}
            >
              <div className="category-left">
                <span className="category-icon">🌾</span>
                <span className="category-title">Crop Planning & Growth</span>
              </div>
              <span className={`category-toggle ${expandedCategories.crop_planning ? 'expanded' : ''}`}>
                <svg viewBox="0 0 24 24" width="16" height="16">
                  <path d="M7 10l5 5 5-5z" fill="currentColor"/>
                </svg>
              </span>
            </div>
            
            <div className={`agent-list ${expandedCategories.crop_planning ? 'expanded' : ''}`} key={`crop_planning_${animationKeys.crop_planning}`}>
              <NavLink className="agent-item" to="/dashboard/crop-selector">
                <span className="agent-icon">🌱</span>
                <span className="agent-name">Crop Selector</span>
                <span className="agent-status active"></span>
              </NavLink>
              
              <div className="agent-item" onClick={() => handleNavigation('/dashboard/seed-selection')}>
                <span className="agent-icon">🌰</span>
                <span className="agent-name">Seed Selection</span>
                <span className="agent-status active"></span>
              </div>
              
              <NavLink className="agent-item" to="/dashboard/soil-health">
                <span className="agent-icon">🌍</span>
                <span className="agent-name">Soil Health</span>
                <span className="agent-status active"></span>
              </NavLink>
              
              <NavLink className="agent-item" to="/dashboard/fertilizer-advisor">
                <span className="agent-icon">💊</span>
                <span className="agent-name">Fertilizer Advisor</span>
                <span className="agent-status active"></span>
              </NavLink>
              
              <NavLink className="agent-item" to="/dashboard/irrigation-planner">
                <span className="agent-icon">💧</span>
                <span className="agent-name">Irrigation Planner</span>
                <span className="agent-status active"></span>
              </NavLink>
              
              <div className="agent-item" onClick={() => handleNavigation('/dashboard/pest-diagnostic')}>
                <span className="agent-icon">🐛</span>
                <span className="agent-name">Pest & Disease Diagnostic</span>
                <span className="agent-status active"></span>
              </div>
              
              <div className="agent-item" onClick={() => handleNavigation('/dashboard/weather-watcher')}>
                <span className="agent-icon">🌤️</span>
                <span className="agent-name">Weather Watcher</span>
                <span className="agent-status active"></span>
              </div>
              
              <div className="agent-item" onClick={() => handleNavigation('/dashboard/growth-monitor')}>
                <span className="agent-icon">📈</span>
                <span className="agent-name">Growth Stage Monitor</span>
                <span className="agent-status active"></span>
              </div>
            </div>
          </div>

          {/* Farm Operations & Automation */}
          <div className="agent-category">
            <div 
              className="category-header" 
              onClick={() => toggleCategory('farm_operations')}
            >
              <div className="category-left">
                <span className="category-icon">🚜</span>
                <span className="category-title">Farm Operations & Automation</span>
              </div>
              <span className={`category-toggle ${expandedCategories.farm_operations ? 'expanded' : ''}`}>
                <svg viewBox="0 0 24 24" width="16" height="16">
                  <path d="M7 10l5 5 5-5z" fill="currentColor"/>
                </svg>
              </span>
            </div>
            
            <div className={`agent-list ${expandedCategories.farm_operations ? 'expanded' : ''}`} key={`farm_operations_${animationKeys.farm_operations}`}>
              <NavLink className="agent-item" to="/dashboard/task-scheduler">
                <span className="agent-icon">📅</span>
                <span className="agent-name">Task Scheduler</span>
                <span className="agent-status active"></span>
              </NavLink>
              
              <div className="agent-item" onClick={() => handleNavigation('/dashboard/machinery-manager')}>
                <span className="agent-icon">🚜</span>
                <span className="agent-name">Machinery & Equipment</span>
                <span className="agent-status active"></span>
              </div>
              
              <div className="agent-item" onClick={() => handleNavigation('/dashboard/drone-commander')}>
                <span className="agent-icon">🚁</span>
                <span className="agent-name">Drone Command</span>
                <span className="agent-status processing"></span>
              </div>
              
              <div className="agent-item" onClick={() => handleNavigation('/dashboard/layout-mapper')}>
                <span className="agent-icon">🗺️</span>
                <span className="agent-name">Farm Layout & Mapping</span>
                <span className="agent-status active"></span>
              </div>
            </div>
          </div>

          {/* Analytics */}
          <div className="agent-category">
            <div 
              className="category-header" 
              onClick={() => toggleCategory('analytics')}
            >
              <div className="category-left">
                <span className="category-icon">📊</span>
                <span className="category-title">Analytics</span>
              </div>
              <span className={`category-toggle ${expandedCategories.analytics ? 'expanded' : ''}`}>
                <svg viewBox="0 0 24 24" width="16" height="16">
                  <path d="M7 10l5 5 5-5z" fill="currentColor"/>
                </svg>
              </span>
            </div>
            
            <div className={`agent-list ${expandedCategories.analytics ? 'expanded' : ''}`} key={`analytics_${animationKeys.analytics}`}>
              <NavLink className="agent-item" to="/dashboard/yield-predictor">
                <span className="agent-icon">📊</span>
                <span className="agent-name">Yield Predictor</span>
                <span className="agent-status active"></span>
              </NavLink>
              
              <div className="agent-item" onClick={() => handleNavigation('/dashboard/profit-optimizer')}>
                <span className="agent-icon">💰</span>
                <span className="agent-name">Profit Optimization</span>
                <span className="agent-status active"></span>
              </div>
              
              <div className="agent-item" onClick={() => handleNavigation('/dashboard/sustainability-tracker')}>
                <span className="agent-icon">🌿</span>
                <span className="agent-name">Carbon & Sustainability</span>
                <span className="agent-status active"></span>
              </div>
              
              <NavLink className="agent-item" to="/dashboard/market-intelligence">
                <span className="agent-icon">📈</span>
                <span className="agent-name">Market Intelligence</span>
                <span className="agent-status active"></span>
              </NavLink>
            </div>
          </div>
        </div>

        {/* User Profile Section */}
        <div className="sidebar-user-profile">
          <div className="user-profile-container">
            <div className="user-profile" onClick={toggleProfileMenu}>
              <div className="user-avatar">
                <span className="user-initials">{user?.username ? user.username.charAt(0).toUpperCase() : 'U'}</span>
              </div>
              <div className="user-info">
                <div className="user-name">{user?.username || 'User'}</div>
                <div className="user-role">{user?.role || 'Farm User'}</div>
              </div>
              <button className="profile-menu-btn">
                <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                  <path d="M6 9l6 6 6-6"/>
                </svg>
              </button>
            </div>
            {showProfileMenu && (
              <div className="profile-dropdown">
                  <div className="profile-dropdown-header">
                    <div className="profile-dropdown-avatar">
                      <span className="user-initials-large">{user?.username ? user.username.charAt(0).toUpperCase() : 'U'}</span>
                    </div>
                    <div className="profile-dropdown-info">
                      <div className="profile-dropdown-name">{user?.username || 'User'}</div>
                      <div className="profile-dropdown-email">{user?.email || 'user@farmxpert.com'}</div>
                    </div>
                  </div>
                  <div className="profile-dropdown-divider"></div>
                  <div className="profile-dropdown-menu">
                    <button className="profile-menu-item" onClick={toggleProfileMenu}>
                      <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                        <path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"/>
                        <circle cx="12" cy="7" r="4"/>
                      </svg>
                      Profile Settings
                    </button>
                    <button className="profile-menu-item" onClick={toggleProfileMenu}>
                      <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                        <path d="M12 20h9"/>
                        <path d="M16.5 3.5a2.121 2.121 0 0 1 3 3L7 19l-4 1 1-4L16.5 3.5z"/>
                      </svg>
                      Edit Profile
                    </button>
                    <button className="profile-menu-item" onClick={toggleProfileMenu}>
                      <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                        <path d="M10.29 3.86L1.82 18a2 2 0 0 0 1.71 3h16.94a2 2 0 0 0 1.71-3L13.71 3.86a2 2 0 0 0-3.42 0z"/>
                        <line x1="12" y1="9" x2="12" y2="13"/>
                        <line x1="12" y1="17" x2="12.01" y2="17"/>
                      </svg>
                      Help & Support
                    </button>
                    <div className="profile-dropdown-divider"></div>
                    <button className="profile-menu-item logout-btn" onClick={onLogout}>
                      <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                        <path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4"/>
                        <polyline points="16,17 21,12 16,7"/>
                        <line x1="21" y1="12" x2="9" y2="12"/>
                      </svg>
                      Sign Out
                    </button>
                  </div>
                </div>
            )}
          </div>
        </div>

        {/* Footer */}
        <div className="sidebar-footer">
          <div className="footer-text">
            <span>© 2024 FarmXpert</span>
            <span>v2.1.0</span>
          </div>
        </div>
      </div>
    </>
  );
};

export default Sidebar;