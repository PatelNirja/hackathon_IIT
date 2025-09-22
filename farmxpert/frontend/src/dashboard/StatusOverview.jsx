import React from 'react';
import '../styles/Dashboard/StatusOverview.css';

const StatusOverview = () => (
  <div className="status-overview">
    <div className="status-card">
      <span className="status-label">ACTIVE</span>
      <span className="status-count">6</span>
    </div>
    <div className="status-card">
      <span className="status-label">PROCESSING</span>
      <span className="status-count processing">2</span>
    </div>
    <div className="status-card">
      <span className="status-label">IDLE</span>
      <span className="status-count idle">15</span>
    </div>
  </div>
);

export default StatusOverview;


