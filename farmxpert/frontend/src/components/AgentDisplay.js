import React, { useState, useEffect } from 'react';
import styled from 'styled-components';
import { motion, AnimatePresence } from 'framer-motion';
import { useAgent } from '../contexts/AgentContext';

const AgentDisplayContainer = styled.div`
  display: flex;
  flex-direction: column;
  gap: 1rem;
`;

const Title = styled.h2`
  color: #333;
  font-size: 1.5rem;
  font-weight: 600;
  margin-bottom: 0.5rem;
  display: flex;
  align-items: center;
  gap: 0.5rem;
`;

const TeamBadge = styled.div`
  background: linear-gradient(45deg, #667eea, #764ba2);
  color: white;
  padding: 0.25rem 0.75rem;
  border-radius: 20px;
  font-size: 0.8rem;
  font-weight: 500;
`;

const Subtitle = styled.p`
  color: #666;
  font-size: 0.9rem;
  margin-bottom: 1.5rem;
`;

const CategoryTabs = styled.div`
  display: flex;
  gap: 0.5rem;
  margin-bottom: 1.5rem;
  flex-wrap: wrap;
`;

const CategoryTab = styled(motion.button).withConfig({
  shouldForwardProp: (prop) => prop !== '$active' && prop !== '$color',
})`
  padding: 0.5rem 1rem;
  border: 2px solid ${props => props.$active ? props.$color : '#e1e5e9'};
  background: ${props => props.$active ? props.$color : 'white'};
  color: ${props => props.$active ? 'white' : '#666'};
  border-radius: 20px;
  font-size: 0.9rem;
  font-weight: 500;
  cursor: pointer;
  transition: all 0.2s ease;

  &:hover {
    border-color: ${props => props.$color};
    background: ${props => props.$active ? props.$color : props.$color + '20'};
  }
`;

const AgentsGrid = styled.div`
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(200px, 1fr));
  gap: 1rem;
`;

const AgentCard = styled(motion.div)`
  background: white;
  border: 2px solid ${props => props.selected ? '#667eea' : '#e1e5e9'};
  border-radius: 12px;
  padding: 1rem;
  cursor: pointer;
  transition: all 0.2s ease;
  position: relative;
  overflow: hidden;

  &:hover {
    border-color: #667eea;
    transform: translateY(-2px);
    box-shadow: 0 4px 12px rgba(102, 126, 234, 0.15);
  }
`;

const AgentAvatar = styled.div`
  width: 50px;
  height: 50px;
  background: linear-gradient(45deg, #4CAF50, #8BC34A);
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 1.5rem;
  margin-bottom: 0.75rem;
`;

const AgentName = styled.h3`
  color: #333;
  font-size: 1rem;
  font-weight: 600;
  margin-bottom: 0.25rem;
`;

const AgentRole = styled.p`
  color: #666;
  font-size: 0.8rem;
  margin-bottom: 0.5rem;
`;

const AgentDescription = styled.p`
  color: #888;
  font-size: 0.75rem;
  line-height: 1.4;
`;

const StatusIndicator = styled.div`
  position: absolute;
  top: 0.5rem;
  right: 0.5rem;
  width: 8px;
  height: 8px;
  background: ${props => props.status === 'active' ? '#4CAF50' : '#ccc'};
  border-radius: 50%;
`;

const LoadingContainer = styled.div`
  display: flex;
  justify-content: center;
  align-items: center;
  padding: 2rem;
  color: #666;
`;

const ErrorContainer = styled.div`
  background: #fee;
  color: #c33;
  padding: 1rem;
  border-radius: 8px;
  border: 1px solid #fcc;
  text-align: center;
`;

const EmptyState = styled.div`
  text-align: center;
  padding: 2rem;
  color: #666;
`;

const AgentDisplay = ({ onAgentSelect, currentAgent }) => {
  const { agents, categories, loading, error, activeAgents } = useAgent();
  const [selectedCategory, setSelectedCategory] = useState('all');
  const [filteredAgents, setFilteredAgents] = useState([]);

  // Filter agents based on selected category
  useEffect(() => {
    if (selectedCategory === 'all') {
      setFilteredAgents(agents);
    } else {
      const category = categories.find(cat => cat.key === selectedCategory);
      if (category) {
        const categoryAgents = agents.filter(agent => 
          category.agents.includes(agent.indian_name)
        );
        setFilteredAgents(categoryAgents);
      } else {
        setFilteredAgents(agents);
      }
    }
  }, [selectedCategory, agents, categories]);

  const handleAgentClick = (agent) => {
    onAgentSelect(agent);
  };

  const getAgentStatus = (agentName) => {
    const activeAgent = activeAgents.find(active => 
      active.indian_name === agentName || active.key === agentName
    );
    return activeAgent ? 'active' : 'inactive';
  };

  if (loading) {
    return (
      <AgentDisplayContainer>
        <Title>🌾 FarmXpert AI Team</Title>
        <LoadingContainer>Loading agents...</LoadingContainer>
      </AgentDisplayContainer>
    );
  }

  if (error) {
    return (
      <AgentDisplayContainer>
        <Title>🌾 FarmXpert AI Team</Title>
        <ErrorContainer>Error loading agents: {error}</ErrorContainer>
      </AgentDisplayContainer>
    );
  }

  return (
    <AgentDisplayContainer>
      <Title>
        🌾 FarmXpert AI Team
        <TeamBadge>Team {agents.length}</TeamBadge>
      </Title>
      <Subtitle>
        Meet your AI farming assistants. Click on any agent to start a conversation or mention them with @ in the chat.
      </Subtitle>

      <CategoryTabs>
        <CategoryTab
          $active={selectedCategory === 'all'}
          $color="#667eea"
          onClick={() => setSelectedCategory('all')}
          whileHover={{ scale: 1.05 }}
          whileTap={{ scale: 0.95 }}
        >
          All Agents ({agents.length})
        </CategoryTab>
        {categories.map(category => (
          <CategoryTab
            key={category.key}
            $active={selectedCategory === category.key}
            $color={category.color}
            onClick={() => setSelectedCategory(category.key)}
            whileHover={{ scale: 1.05 }}
            whileTap={{ scale: 0.95 }}
          >
            {category.name} ({category.agent_count})
          </CategoryTab>
        ))}
      </CategoryTabs>

      <AnimatePresence mode="wait">
        <motion.div
          key={selectedCategory}
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          exit={{ opacity: 0, y: -20 }}
          transition={{ duration: 0.3 }}
        >
          {filteredAgents.length === 0 ? (
            <EmptyState>
              No agents found in this category.
            </EmptyState>
          ) : (
            <AgentsGrid>
              {filteredAgents.map(agent => (
                <AgentCard
                  key={agent.key}
                  selected={currentAgent?.key === agent.key}
                  onClick={() => handleAgentClick(agent)}
                  whileHover={{ scale: 1.02 }}
                  whileTap={{ scale: 0.98 }}
                  initial={{ opacity: 0, scale: 0.9 }}
                  animate={{ opacity: 1, scale: 1 }}
                  transition={{ duration: 0.2 }}
                >
                  <StatusIndicator status={getAgentStatus(agent.indian_name)} />
                  <AgentAvatar>{agent.avatar}</AgentAvatar>
                  <AgentName>{agent.indian_name}</AgentName>
                  <AgentRole>{agent.role}</AgentRole>
                  <AgentDescription>{agent.description}</AgentDescription>
                </AgentCard>
              ))}
            </AgentsGrid>
          )}
        </motion.div>
      </AnimatePresence>
    </AgentDisplayContainer>
  );
};

export default AgentDisplay;
