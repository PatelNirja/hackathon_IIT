import React from 'react';

function Agents() {
  const agents = [
    {
      category: "Crop Planning",
      agents: [
        { name: "Crop Selector", status: "active", description: "Recommends best crops based on soil and climate" },
        { name: "Seed Selection", status: "active", description: "Suggests optimal seed varieties" },
        { name: "Soil Health", status: "active", description: "Interprets soil data and advises on amendments" },
        { name: "Fertilizer Advisor", status: "active", description: "Plans fertilizer application schedules" },
        { name: "Irrigation Planner", status: "active", description: "Provides smart irrigation advice" },
        { name: "Pest & Disease Diagnostic", status: "active", description: "Recommends pest treatments" },
        { name: "Weather Watcher", status: "active", description: "Monitors weather conditions" },
        { name: "Growth Stage Monitor", status: "active", description: "Tracks crop development stages" }
      ]
    },
    {
      category: "Farm Operations",
      agents: [
        { name: "Task Scheduler", status: "active", description: "Suggests daily/weekly task plans" },
        { name: "Machinery & Equipment", status: "active", description: "Advises on farm equipment use" },
        { name: "Farm Layout & Mapping", status: "active", description: "Helps with field organization" }
      ]
    },
    {
      category: "Analytics",
      agents: [
        { name: "Yield Predictor", status: "active", description: "Estimates crop yields" },
        { name: "Profit Optimization", status: "active", description: "Evaluates profitability strategies" },
        { name: "Carbon & Sustainability", status: "active", description: "Recommends sustainable practices" }
      ]
    },
    {
      category: "Supply Chain",
      agents: [
        { name: "Market Intelligence", status: "active", description: "Provides market insights and price forecasts" },
        { name: "Logistics & Storage", status: "active", description: "Plans post-harvest activities" },
        { name: "Input Procurement", status: "active", description: "Advises on input purchases" },
        { name: "Crop Insurance & Risk", status: "active", description: "Guides on insurance plans" }
      ]
    },
    {
      category: "Support",
      agents: [
        { name: "Farmer Coach", status: "active", description: "Provides educational support and mentoring" },
        { name: "Compliance & Certification", status: "active", description: "Guides through certification processes" },
        { name: "Community Engagement", status: "active", description: "Facilitates peer networking" }
      ]
    }
  ];

  return (
    <div style={{ padding: '2rem' }}>
      <h1>AI Agents</h1>
      <p>All available AI agents and their current status</p>
      
      {agents.map((category, index) => (
        <div key={index} style={{ marginBottom: '2rem' }}>
          <h2 style={{ color: '#1f2937', borderBottom: '2px solid #e5e7eb', paddingBottom: '0.5rem' }}>
            {category.category}
          </h2>
          <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(300px, 1fr))', gap: '1rem', marginTop: '1rem' }}>
            {category.agents.map((agent, agentIndex) => (
              <div key={agentIndex} style={{ 
                background: 'white', 
                padding: '1.5rem', 
                borderRadius: '8px', 
                boxShadow: '0 2px 4px rgba(0,0,0,0.1)',
                border: '1px solid #e5e7eb'
              }}>
                <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '0.5rem' }}>
                  <h3 style={{ margin: 0, color: '#1f2937' }}>{agent.name}</h3>
                  <span style={{ 
                    background: agent.status === 'active' ? '#d1fae5' : '#fef3c7',
                    color: agent.status === 'active' ? '#059669' : '#d97706',
                    padding: '0.25rem 0.75rem',
                    borderRadius: '16px',
                    fontSize: '0.875rem',
                    fontWeight: '500'
                  }}>
                    {agent.status}
                  </span>
                </div>
                <p style={{ color: '#6b7280', margin: 0 }}>{agent.description}</p>
                <button style={{ 
                  marginTop: '1rem',
                  padding: '0.5rem 1rem',
                  background: '#3b82f6',
                  color: 'white',
                  border: 'none',
                  borderRadius: '4px',
                  cursor: 'pointer'
                }}>
                  Test Agent
                </button>
              </div>
            ))}
          </div>
        </div>
      ))}
    </div>
  );
}

export default Agents;
