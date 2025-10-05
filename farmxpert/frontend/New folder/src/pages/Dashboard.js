import React, { useState, useEffect } from 'react';
import axios from 'axios';
const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

const Dashboard = () => {
  const [farmData, setFarmData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    fetchFarmData();
  }, []);

  const fetchFarmData = async () => {
    try {
      setLoading(true);
      // Fetch farm summary data from API
      const response = await axios.get(`${API_BASE_URL}/api/farms/1/summary`);
      setFarmData(response.data);
    } catch (err) {
      console.error('Error fetching farm data:', err);
      setError('Failed to load farm data');
    } finally {
      setLoading(false);
    }
  };

  const handleTaskComplete = async (taskId) => {
    try {
      await axios.put(`${API_BASE_URL}/api/tasks/${taskId}/complete`);
      fetchFarmData(); // Refresh data
    } catch (err) {
      console.error('Error completing task:', err);
    }
  };

  if (loading) {
    return (
      <div style={{ padding: '20px', textAlign: 'center' }}>
        <div>Loading farm data...</div>
      </div>
    );
  }

  if (error) {
    return (
      <div style={{ padding: '20px', textAlign: 'center', color: 'red' }}>
        <div>{error}</div>
        <button onClick={fetchFarmData} style={{ marginTop: '10px', padding: '8px 16px' }}>
          Retry
        </button>
      </div>
    );
  }

  return (
    <div style={{ padding: '20px' }}>
      <h1 style={{ marginBottom: '20px', color: '#2c3e50' }}>Farm Dashboard</h1>
      
      {farmData ? (
        <>
          {/* Farm Overview */}
          <div style={{ 
            backgroundColor: '#ecf0f1', 
            padding: '20px', 
            borderRadius: '8px', 
            marginBottom: '20px' 
          }}>
            <h2 style={{ marginTop: 0, color: '#34495e' }}>Farm Overview</h2>
            <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(200px, 1fr))', gap: '20px' }}>
              <div>
                <strong>Farm Name:</strong> {farmData.farm?.name || 'N/A'}
              </div>
              <div>
                <strong>Location:</strong> {farmData.farm?.location || 'N/A'}
              </div>
              <div>
                <strong>Size:</strong> {farmData.farm?.size_acres || 0} acres
              </div>
              <div>
                <strong>Active Crops:</strong> {farmData.active_crops || 0}
              </div>
            </div>
          </div>

          {/* Quick Stats */}
          <div style={{ 
            display: 'grid', 
            gridTemplateColumns: 'repeat(auto-fit, minmax(150px, 1fr))', 
            gap: '15px', 
            marginBottom: '20px' 
          }}>
            <div style={{ 
              backgroundColor: '#3498db', 
              color: 'white', 
              padding: '15px', 
              borderRadius: '8px', 
              textAlign: 'center' 
            }}>
              <div style={{ fontSize: '24px', fontWeight: 'bold' }}>
                {farmData.pending_tasks || 0}
              </div>
              <div>Pending Tasks</div>
            </div>
            <div style={{ 
              backgroundColor: '#e74c3c', 
              color: 'white', 
              padding: '15px', 
              borderRadius: '8px', 
              textAlign: 'center' 
            }}>
              <div style={{ fontSize: '24px', fontWeight: 'bold' }}>
                {farmData.today_tasks || 0}
              </div>
              <div>Today's Tasks</div>
            </div>
            <div style={{ 
              backgroundColor: '#27ae60', 
              color: 'white', 
              padding: '15px', 
              borderRadius: '8px', 
              textAlign: 'center' 
            }}>
              <div style={{ fontSize: '24px', fontWeight: 'bold' }}>
                {farmData.total_yield_this_year || 0}
              </div>
              <div>Total Yield (tons)</div>
            </div>
            <div style={{ 
              backgroundColor: '#f39c12', 
              color: 'white', 
              padding: '15px', 
              borderRadius: '8px', 
              textAlign: 'center' 
            }}>
              <div style={{ fontSize: '24px', fontWeight: 'bold' }}>
                ${farmData.total_value_this_year || 0}
              </div>
              <div>Total Value</div>
            </div>
          </div>

          {/* Today's Tasks */}
          <div style={{ 
            backgroundColor: '#ecf0f1', 
            padding: '20px', 
            borderRadius: '8px', 
            marginBottom: '20px' 
          }}>
            <h2 style={{ marginTop: 0, color: '#34495e' }}>Today's Tasks</h2>
            {farmData.today_tasks && farmData.today_tasks.length > 0 ? (
              <div style={{ display: 'flex', flexDirection: 'column', gap: '10px' }}>
                {farmData.today_tasks.map((task) => (
                  <div key={task.id} style={{ 
                    backgroundColor: 'white', 
                    padding: '15px', 
                    borderRadius: '5px', 
                    border: '1px solid #bdc3c7',
                    display: 'flex',
                    justifyContent: 'space-between',
                    alignItems: 'center'
                  }}>
                    <div>
                      <div style={{ fontWeight: 'bold' }}>{task.title}</div>
                      <div style={{ color: '#7f8c8d', fontSize: '14px' }}>
                        {task.description}
                      </div>
                    </div>
                    <button
                      onClick={() => handleTaskComplete(task.id)}
                      style={{
                        backgroundColor: '#27ae60',
                        color: 'white',
                        border: 'none',
                        padding: '8px 16px',
                        borderRadius: '4px',
                        cursor: 'pointer'
                      }}
                    >
                      Complete
                    </button>
                  </div>
                ))}
              </div>
            ) : (
              <div style={{ color: '#7f8c8d', textAlign: 'center' }}>
                No tasks scheduled for today
              </div>
            )}
          </div>

          {/* Recent Yields */}
          {farmData.recent_yields && farmData.recent_yields.length > 0 && (
            <div style={{ 
              backgroundColor: '#ecf0f1', 
              padding: '20px', 
              borderRadius: '8px' 
            }}>
              <h2 style={{ marginTop: 0, color: '#34495e' }}>Recent Yields</h2>
              <div style={{ display: 'flex', flexDirection: 'column', gap: '10px' }}>
                {farmData.recent_yields.slice(0, 5).map((yield_record) => (
                  <div key={yield_record.id} style={{ 
                    backgroundColor: 'white', 
                    padding: '15px', 
                    borderRadius: '5px', 
                    border: '1px solid #bdc3c7'
                  }}>
                    <div style={{ fontWeight: 'bold' }}>
                      {yield_record.crop?.crop_type} - {yield_record.quantity_tons} tons
                    </div>
                    <div style={{ color: '#7f8c8d', fontSize: '14px' }}>
                      Harvested: {new Date(yield_record.harvest_date).toLocaleDateString()}
                      {yield_record.total_value && ` - Value: $${yield_record.total_value}`}
                    </div>
                  </div>
                ))}
              </div>
            </div>
          )}
        </>
      ) : (
        <div style={{ textAlign: 'center', color: '#7f8c8d' }}>
          No farm data available
        </div>
      )}
    </div>
  );
};

export default Dashboard;
