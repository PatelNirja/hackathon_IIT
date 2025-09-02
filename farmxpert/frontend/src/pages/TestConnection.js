import React, { useState } from 'react';
import styled from 'styled-components';
import apiService from '../services/api';

const TestContainer = styled.div`
  padding: 2rem;
  max-width: 800px;
  margin: 0 auto;
`;

const TestCard = styled.div`
  background: white;
  border-radius: 8px;
  padding: 1.5rem;
  margin-bottom: 1rem;
  box-shadow: 0 2px 4px rgba(0,0,0,0.1);
`;

const TestButton = styled.button`
  background: #4CAF50;
  color: white;
  border: none;
  padding: 0.75rem 1.5rem;
  border-radius: 4px;
  cursor: pointer;
  margin-right: 1rem;
  margin-bottom: 0.5rem;
  
  &:hover {
    background: #45a049;
  }
  
  &:disabled {
    background: #cccccc;
    cursor: not-allowed;
  }
`;

const ResultBox = styled.div`
  background: #f5f5f5;
  border: 1px solid #ddd;
  border-radius: 4px;
  padding: 1rem;
  margin-top: 1rem;
  font-family: monospace;
  white-space: pre-wrap;
  max-height: 300px;
  overflow-y: auto;
`;

const StatusIndicator = styled.span`
  display: inline-block;
  width: 12px;
  height: 12px;
  border-radius: 50%;
  margin-right: 0.5rem;
  
  &.success {
    background: #4CAF50;
  }
  
  &.error {
    background: #f44336;
  }
  
  &.pending {
    background: #ff9800;
  }
`;

const TestConnection = () => {
  const [results, setResults] = useState({});
  const [loading, setLoading] = useState({});

  const runTest = async (testName, testFunction) => {
    setLoading(prev => ({ ...prev, [testName]: true }));
    setResults(prev => ({ ...prev, [testName]: 'Running test...' }));
    
    try {
      const result = await testFunction();
      setResults(prev => ({ 
        ...prev, 
        [testName]: `✅ SUCCESS\n${JSON.stringify(result, null, 2)}` 
      }));
    } catch (error) {
      setResults(prev => ({ 
        ...prev, 
        [testName]: `❌ ERROR\n${error.message}\n\nFull error:\n${JSON.stringify(error.response?.data || error, null, 2)}` 
      }));
    } finally {
      setLoading(prev => ({ ...prev, [testName]: false }));
    }
  };

  const tests = [
    {
      name: 'Health Check',
              function: () => apiService.healthCheck()
    },
    {
      name: 'List Agents',
              function: () => apiService.getSystemStatus()
    },
    {
      name: 'Orchestrate Test',
      function: () => apiService.processQuery("What crops should I plant this season?", null)
    }
  ];

  const runAllTests = async () => {
    for (const test of tests) {
      await runTest(test.name, test.function);
      // Small delay between tests
      await new Promise(resolve => setTimeout(resolve, 500));
    }
  };

  return (
    <TestContainer>
      <h1>🔍 Backend Connection Test</h1>
      <p>This page helps test the connection between the React frontend and FastAPI backend.</p>
      
      <TestCard>
        <h3>Quick Tests</h3>
        <TestButton onClick={runAllTests} disabled={Object.values(loading).some(Boolean)}>
          Run All Tests
        </TestButton>
        
        {tests.map(test => (
          <TestButton 
            key={test.name}
            onClick={() => runTest(test.name, test.function)}
            disabled={loading[test.name]}
          >
            {loading[test.name] ? 'Testing...' : `Test ${test.name}`}
          </TestButton>
        ))}
      </TestCard>

      {Object.entries(results).map(([testName, result]) => (
        <TestCard key={testName}>
          <h3>
            <StatusIndicator className={
              result.includes('✅') ? 'success' : 
              result.includes('❌') ? 'error' : 'pending'
            } />
            {testName}
          </h3>
          <ResultBox>{result}</ResultBox>
        </TestCard>
      ))}

      <TestCard>
        <h3>Connection Info</h3>
        <p><strong>Frontend URL:</strong> {window.location.origin}</p>
        <p><strong>Backend URL:</strong> {process.env.REACT_APP_API_URL || 'http://localhost:8000'}</p>
        <p><strong>API Base URL:</strong> {apiService.baseURL || 'Not set'}</p>
      </TestCard>
    </TestContainer>
  );
};

export default TestConnection;
