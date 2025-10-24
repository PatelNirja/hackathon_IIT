import React from 'react';
import { Wifi, WifiOff } from 'lucide-react';

const OfflineIndicator = ({ isOnline = false, message = "Backend server is not running. Using offline mode." }) => {
  if (isOnline) return null;

  return (
    <div className="offline-indicator">
      <div className="offline-content">
        <WifiOff size={16} />
        <span>{message}</span>
      </div>
    </div>
  );
};

export default OfflineIndicator;

