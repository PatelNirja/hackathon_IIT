import React, { useState } from 'react';
import '../styles/Dashboard/AgentDetails.css';

const AGENT_INFO = {
  'super-agent': {
    name: 'SuperAgent',
    description: 'Your intelligent agricultural assistant that coordinates all specialized agents',
    capabilities: [
      'Coordinates all specialized agents',
      'Provides comprehensive farming advice',
      'Analyzes multiple data sources',
      'Synthesizes responses from multiple experts'
    ],
    tools: ['Soil Analysis', 'Weather Data', 'Market Intelligence', 'Crop Planning', 'Pest Management']
  },
  'crop_selector': {
    name: 'Crop Selector Agent',
    description: 'Helps select the best crops based on soil, weather, and market conditions',
    capabilities: ['Analyzes soil conditions', 'Considers weather patterns', 'Evaluates market demand', 'Provides crop recommendations'],
    tools: ['Soil Analysis', 'Weather Data', 'Market Intelligence', 'Crop Database']
  },
  'soil_health': {
    name: 'Soil Health Agent',
    description: 'Analyzes soil conditions and provides health recommendations',
    capabilities: ['Soil nutrient analysis', 'pH level assessment', 'Organic matter evaluation', 'Soil improvement recommendations'],
    tools: ['Soil Testing', 'Nutrient Analysis', 'pH Monitoring']
  },
  'fertilizer_advisor': {
    name: 'Fertilizer Advisor Agent',
    description: 'Provides fertilizer recommendations based on soil analysis',
    capabilities: ['Nutrient deficiency identification', 'Fertilizer dosage calculation', 'Application timing guidance', 'Organic alternatives'],
    tools: ['Soil Analysis', 'Fertilizer Database', 'Dosage Calculator']
  },
  'irrigation_planner': {
    name: 'Irrigation Planner Agent',
    description: 'Plans irrigation schedules based on weather and crop needs',
    capabilities: ['Water requirement calculation', 'Irrigation scheduling', 'Water conservation strategies', 'System optimization'],
    tools: ['Weather Data', 'Water Calculator', 'Irrigation Systems']
  },
  'yield_predictor': {
    name: 'Yield Predictor Agent',
    description: 'Predicts crop yields based on various factors',
    capabilities: ['Historical data analysis', 'Weather impact assessment', 'Yield forecasting', 'Risk evaluation'],
    tools: ['Historical Data', 'Weather Models', 'Yield Algorithms']
  },
  'market_intelligence': {
    name: 'Market Intelligence Agent',
    description: 'Provides market insights and price trends',
    capabilities: ['Price trend analysis', 'Market demand forecasting', 'Competitive analysis', 'Selling recommendations'],
    tools: ['Market Data', 'Price APIs', 'Demand Models']
  }
};

const AgentDetails = ({ agent }) => {
  const [isVisible, setIsVisible] = useState(false);
  const info = AGENT_INFO[agent] || AGENT_INFO['super-agent'];
  
  // Calculate if content might overflow (rough estimate)
  const hasLongContent = info.capabilities.length > 3 || info.tools.length > 4;
  
  const toggleVisibility = () => {
    setIsVisible(!isVisible);
  };
  
  return (
    <div className={`agent-details-wrapper ${isVisible ? 'expanded' : 'collapsed'}`}>
      {/* Agent Details Container */}
      <div className="container-agent" id="agent-details-panel">
        <div className="header-agent">
          <h3>Agent Details</h3>
          {/* Toggle Button - Only visible when expanded */}
          {isVisible && (
            <button 
              className="agent-details-toggle"
              onClick={toggleVisibility}
              aria-label="Hide agent details"
            >
              <div className="hamburger-icon">
                <span></span>
                <span></span>
                <span></span>
              </div>
            </button>
          )}
        </div>
        <div className={`content-agent ${hasLongContent ? 'always-visible-scroll' : ''}`}>
          <div className="info-agent">
            <div className="avatar-large-agent">🤖</div>
            <h4>{info.name}</h4>
            <p>{info.description}</p>
          </div>
          <div className="capabilities-agent">
            <h5>Capabilities</h5>
            <ul>
              {info.capabilities.map((capability, index) => (
                <li key={index}>{capability}</li>
              ))}
            </ul>
          </div>
          <div className="tools-agent">
            <h5>Available Tools</h5>
            <div className="list-agent">
              {info.tools.map((tool, index) => (
                <span key={index} className="tag-agent">{tool}</span>
              ))}
            </div>
          </div>
        </div>
      </div>
      
      {/* Collapsed State Toggle Button - Only visible when collapsed */}
      {/* {!isVisible && (
        <button 
          className="agent-details-toggle collapsed-toggle"
          onClick={toggleVisibility}
          aria-label="Show agent details"
        >
          <div className="hamburger-icon">
            <span></span>
            <span></span>
            <span></span>
          </div>
        </button>
      )} */}
    </div>
  );
};

export default AgentDetails;