import React, { useState } from 'react';
import styled from 'styled-components';
import { motion } from 'framer-motion';
import { useOrchestrator } from '../contexts/OrchestratorContext';

// Import orchestrator components
import EnhancedChatInterface from '../components/orchestrator/EnhancedChatInterface';
import AgentActivationChips from '../components/orchestrator/AgentActivationChips';
import ReasoningTree from '../components/orchestrator/ReasoningTree';
import WorkflowVisualizer from '../components/orchestrator/WorkflowVisualizer';
import VoiceInterface from '../components/orchestrator/VoiceInterface';

const DemoContainer = styled.div`
  min-height: 100vh;
  background: linear-gradient(135deg, #f8fafc 0%, #e2e8f0 100%);
  padding: 2rem;
  font-family: 'Inter', sans-serif;
`;

const DemoHeader = styled.div`
  text-align: center;
  margin-bottom: 2rem;
`;

const DemoTitle = styled.h1`
  font-size: 2.5rem;
  font-weight: 800;
  color: #1f2937;
  margin-bottom: 0.5rem;
`;

const DemoSubtitle = styled.p`
  font-size: 1.125rem;
  color: #6b7280;
  margin-bottom: 2rem;
`;

const DemoSection = styled(motion.div)`
  background: white;
  border-radius: 16px;
  padding: 2rem;
  margin-bottom: 2rem;
  box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
  border: 1px solid #e5e7eb;
`;

const SectionTitle = styled.h2`
  font-size: 1.5rem;
  font-weight: 700;
  color: #1f2937;
  margin-bottom: 1rem;
  display: flex;
  align-items: center;
  gap: 0.75rem;
`;

const SectionDescription = styled.p`
  color: #6b7280;
  margin-bottom: 1.5rem;
  line-height: 1.6;
`;

const DemoControls = styled.div`
  display: flex;
  gap: 1rem;
  margin-bottom: 1rem;
  flex-wrap: wrap;
`;

const DemoButton = styled(motion.button)`
  padding: 0.75rem 1.5rem;
  background: linear-gradient(135deg, #3b82f6, #1d4ed8);
  color: white;
  border: none;
  border-radius: 8px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.2s ease;
  
  &:hover {
    transform: translateY(-2px);
    box-shadow: 0 4px 12px rgba(59, 130, 246, 0.3);
  }
  
  &:disabled {
    opacity: 0.5;
    cursor: not-allowed;
    transform: none;
  }
`;

const OrchestratorDemo = () => {
  const [currentDemo, setCurrentDemo] = useState('chat');
  const {
    messages,
    loading: isProcessing,
    currentWorkflow: workflow,
    session,
    agentStatuses,
    reasoningTree
  } = useOrchestrator();

  // Convert agent statuses to the format expected by AgentActivationChips
  const getActiveAgents = () => {
    if (!workflow || !workflow.tasks) return [];
    
    return workflow.tasks
      .filter(task => task.status === 'running' || task.status === 'completed')
      .map(task => ({
        id: task.id,
        name: task.agent_name,
        status: task.status
      }));
  };



  // Convert workflow tasks to reasoning tree format
  const getReasoningTreeData = () => {
    if (!workflow || !workflow.tasks) return [];
    
    return workflow.tasks
      .filter(task => task.status === 'completed' && task.outputs)
      .map(task => ({
        id: task.id,
        name: task.agent_name,
        status: task.status,
        reasoning: task.outputs.reasoning || 'Analysis completed',
        recommendations: task.outputs.recommendations || [],
        warnings: task.outputs.warnings || [],
        insights: task.outputs.insights || [],
        execution_time: task.execution_time || 0
      }));
  };

  const handleVoiceInput = (transcript) => {
    console.log('Voice input received:', transcript);
    // You can integrate this with the chat interface
  };

  const renderChatDemo = () => (
    <DemoSection
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.5 }}
    >
      <SectionTitle>🤖 Enhanced Chat Interface</SectionTitle>
      <SectionDescription>
        Experience the complete MetaGPT-style chat interface with real-time workflow visualization, 
        agent activation tracking, and voice interaction capabilities.
      </SectionDescription>
      
      <div style={{ height: '600px', border: '1px solid #e5e7eb', borderRadius: '12px', overflow: 'hidden' }}>
        <EnhancedChatInterface />
      </div>
    </DemoSection>
  );

  const renderAgentChipsDemo = () => (
    <DemoSection
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.5 }}
    >
      <SectionTitle>🎯 Agent Activation Chips</SectionTitle>
      <SectionDescription>
        Visual representation of active agents with real-time status indicators and interactive elements.
      </SectionDescription>
      
      <AgentActivationChips
        agents={getActiveAgents()}
        onAgentClick={(agent) => console.log('Agent clicked:', agent)}
        showStatus={true}
      />
    </DemoSection>
  );

  const renderWorkflowDemo = () => (
    <DemoSection
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.5 }}
    >
      <SectionTitle>🔄 Workflow Visualizer</SectionTitle>
      <SectionDescription>
        Step-by-step visualization of the agent workflow execution with progress tracking and status updates.
      </SectionDescription>
      
      <WorkflowVisualizer
        workflow={workflow}
        isActive={isProcessing}
        onStepClick={(step, index) => console.log('Step clicked:', step, index)}
      />
    </DemoSection>
  );

  const renderReasoningDemo = () => (
    <DemoSection
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.5 }}
    >
      <SectionTitle>🧠 Reasoning Tree</SectionTitle>
      <SectionDescription>
        Expandable reasoning trees showing agent outputs, recommendations, and insights in a hierarchical structure.
      </SectionDescription>
      
      <ReasoningTree
        data={getReasoningTreeData()}
        defaultExpanded={false}
        onNodeClick={(node) => console.log('Node clicked:', node)}
      />
    </DemoSection>
  );

  const renderVoiceDemo = () => (
    <DemoSection
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.5 }}
    >
      <SectionTitle>🎤 Voice Interface</SectionTitle>
      <SectionDescription>
        Speech-to-text and text-to-speech capabilities with multilingual support for English and Hindi.
      </SectionDescription>
      
      <VoiceInterface
        onVoiceInput={handleVoiceInput}
        textToSpeak="Hello! I'm your FarmXpert AI assistant. How can I help you with your farming needs today?"
        supportedLanguages={['en', 'hi']}
        defaultLanguage="en"
      />
    </DemoSection>
  );

  const renderFullDemo = () => (
    <DemoSection
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.5 }}
    >
      <SectionTitle>🚀 Complete Orchestrator Experience</SectionTitle>
      <SectionDescription>
        All components working together to provide a comprehensive AI farming assistant experience.
      </SectionDescription>
      
      <div style={{ height: '800px', border: '1px solid #e5e7eb', borderRadius: '12px', overflow: 'hidden' }}>
        <EnhancedChatInterface />
      </div>
    </DemoSection>
  );

  return (
    <DemoContainer>
      <DemoHeader>
        <DemoTitle>FarmXpert Phase 2 Demo</DemoTitle>
        <DemoSubtitle>
          Experience the enhanced orchestrator components with MetaGPT-style interface
        </DemoSubtitle>
        
        <DemoControls>
          <DemoButton
            onClick={() => setCurrentDemo('chat')}
            style={{ background: currentDemo === 'chat' ? '#10b981' : undefined }}
            whileHover={{ scale: 1.05 }}
            whileTap={{ scale: 0.95 }}
          >
            💬 Chat Interface
          </DemoButton>
          
          <DemoButton
            onClick={() => setCurrentDemo('agents')}
            style={{ background: currentDemo === 'agents' ? '#10b981' : undefined }}
            whileHover={{ scale: 1.05 }}
            whileTap={{ scale: 0.95 }}
          >
            🎯 Agent Chips
          </DemoButton>
          
          <DemoButton
            onClick={() => setCurrentDemo('workflow')}
            style={{ background: currentDemo === 'workflow' ? '#10b981' : undefined }}
            whileHover={{ scale: 1.05 }}
            whileTap={{ scale: 0.95 }}
          >
            🔄 Workflow
          </DemoButton>
          
          <DemoButton
            onClick={() => setCurrentDemo('reasoning')}
            style={{ background: currentDemo === 'reasoning' ? '#10b981' : undefined }}
            whileHover={{ scale: 1.05 }}
            whileTap={{ scale: 0.95 }}
          >
            🧠 Reasoning Tree
          </DemoButton>
          
          <DemoButton
            onClick={() => setCurrentDemo('voice')}
            style={{ background: currentDemo === 'voice' ? '#10b981' : undefined }}
            whileHover={{ scale: 1.05 }}
            whileTap={{ scale: 0.95 }}
          >
            🎤 Voice Interface
          </DemoButton>
          
          <DemoButton
            onClick={() => setCurrentDemo('full')}
            style={{ background: currentDemo === 'full' ? '#10b981' : undefined }}
            whileHover={{ scale: 1.05 }}
            whileTap={{ scale: 0.95 }}
          >
            🚀 Full Experience
          </DemoButton>
        </DemoControls>
      </DemoHeader>

      {currentDemo === 'chat' && renderChatDemo()}
      {currentDemo === 'agents' && renderAgentChipsDemo()}
      {currentDemo === 'workflow' && renderWorkflowDemo()}
      {currentDemo === 'reasoning' && renderReasoningDemo()}
      {currentDemo === 'voice' && renderVoiceDemo()}
      {currentDemo === 'full' && renderFullDemo()}
    </DemoContainer>
  );
};

export default OrchestratorDemo;
