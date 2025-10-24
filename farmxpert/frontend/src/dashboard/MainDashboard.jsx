import React from 'react';
import { Routes, Route, Navigate } from 'react-router-dom';
import FarmInformation from './FarmInformation';
import Profile from './Profile';
import Sidebar from './Sidebar';
import Ai from "./DashboardLayout"
import '../styles/Dashboard/MainDashboard.css';

const MainDashboard = () => {
  const handleLogout = () => {
    // Handle logout logic here
    console.log('Logout clicked');
  };
  
  return (
    <div className="main-dashboard-layout">
      <Sidebar isOpen={true} onLogout={handleLogout} />
      <div className="main-dashboard-content">
        <Routes>
          <Route path="/farm-information" element={<FarmInformation />} />
          <Route path="/profile" element={<Profile />} />
          <Route path="/orchestrator/*" element={<Ai />} />
          <Route path="/" element={<Navigate to="/dashboard/farm-information" replace />} />
          <Route path="*" element={<Navigate to="/dashboard/farm-information" replace />} />
        </Routes>
      </div>
    </div>
  );
};

export default MainDashboard;
