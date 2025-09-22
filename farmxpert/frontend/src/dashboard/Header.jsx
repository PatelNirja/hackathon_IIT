import React from 'react';
import { useAuth } from '../contexts/AuthContext';
import '../styles/Dashboard/Header.css';

const Header = ({ farmData, showProfileMenu, toggleProfileMenu, onLogout }) => {
  const { user } = useAuth();

  return (
    <div className="dashboard-header">
      <div className="farm-info">
        <h2>{farmData.farm_name}</h2>
        <div className="farm-location">{farmData.location} • {farmData.size_acres} acres</div>
      </div>
      <div className="header-right">
        <div className="weather-widget">
          <div className="weather-icon">☀️</div>
          <div className="weather-info">
            <div className="temperature">{farmData.weather.temperature}°F</div>
            <div className="condition">{farmData.weather.condition}</div>
          </div>
        </div>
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
    </div>
  );
};

export default Header;


