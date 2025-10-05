import React from 'react';
import { NavLink, useLocation } from 'react-router-dom';
import styled from 'styled-components';
import { motion, AnimatePresence } from 'framer-motion';
import { 
  Home, 
  Bot, 
  MessageCircle, 
  BarChart3, 
  Settings, 
  X,
  Crop,
  Wrench,
  TrendingUp,
  Truck,
  Users
} from 'lucide-react';

const SidebarContainer = styled(motion.aside).withConfig({
  shouldForwardProp: (prop) => prop !== 'isOpen',
})`
  position: fixed;
  top: 70px;
  left: 0;
  width: 280px;
  height: calc(100vh - 70px);
  background: white;
  border-right: 1px solid #e2e8f0;
  z-index: 999;
  overflow-y: auto;
  box-shadow: 4px 0 20px rgba(0, 0, 0, 0.05);
  
  @media (max-width: 768px) {
    transform: ${props => props.isOpen ? 'translateX(0)' : 'translateX(-100%)'};
    width: 100%;
    z-index: 1001;
  }
`;

const SidebarHeader = styled.div`
  padding: 1.5rem;
  border-bottom: 1px solid #e2e8f0;
  display: flex;
  align-items: center;
  justify-content: space-between;
`;

const SidebarTitle = styled.h2`
  font-size: 1.1rem;
  font-weight: 600;
  color: #1e293b;
`;

const CloseButton = styled(motion.button)`
  background: none;
  border: none;
  color: #64748b;
  cursor: pointer;
  padding: 0.25rem;
  border-radius: 4px;
  display: none;
  
  @media (max-width: 768px) {
    display: block;
  }
  
  &:hover {
    background: #f1f5f9;
  }
`;

const Navigation = styled.nav`
  padding: 1rem 0;
`;

const NavSection = styled.div`
  margin-bottom: 2rem;
`;

const SectionTitle = styled.h3`
  font-size: 0.75rem;
  font-weight: 600;
  color: #64748b;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  padding: 0 1.5rem;
  margin-bottom: 0.5rem;
`;

const NavItem = styled(NavLink)`
  display: flex;
  align-items: center;
  gap: 0.75rem;
  padding: 0.75rem 1.5rem;
  color: #64748b;
  text-decoration: none;
  transition: all 0.2s ease;
  position: relative;
  
  &:hover {
    background: #f8fafc;
    color: #1e293b;
  }
  
  &.active {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    color: white;
    
    &::before {
      content: '';
      position: absolute;
      left: 0;
      top: 0;
      bottom: 0;
      width: 3px;
      background: #10b981;
    }
  }
`;

const IconWrapper = styled.div`
  width: 20px;
  height: 20px;
  display: flex;
  align-items: center;
  justify-content: center;
`;

const AgentGrid = styled.div`
  display: grid;
  grid-template-columns: 1fr;
  gap: 0.25rem;
  padding: 0 1.5rem;
`;

const AgentItem = styled(motion.div)`
  display: flex;
  align-items: center;
  gap: 0.5rem;
  padding: 0.5rem 0.75rem;
  border-radius: 6px;
  font-size: 0.875rem;
  color: #64748b;
  cursor: pointer;
  transition: all 0.2s ease;
  
  &:hover {
    background: #f1f5f9;
    color: #1e293b;
  }
`;

const AgentIcon = styled.div`
  width: 16px;
  height: 16px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 0.75rem;
`;

const Sidebar = ({ isOpen, onClose }) => {
  const location = useLocation();

  const mainNavItems = [
    { path: '/', icon: Home, label: 'Dashboard' },
    { path: '/chat', icon: MessageCircle, label: 'AI Chat' },
    { path: '/analytics', icon: BarChart3, label: 'Analytics' },
    { path: '/settings', icon: Settings, label: 'Settings' },
    { path: '/test', icon: Bot, label: 'Test Connection' },
  ];

  const agentCategories = [
    {
      title: 'Crop Planning',
      icon: Crop,
      agents: [
        { name: 'Crop Selector', status: 'active' },
        { name: 'Seed Selection', status: 'active' },
        { name: 'Soil Health', status: 'active' },
        { name: 'Fertilizer Advisor', status: 'active' },
      ]
    },
    {
      title: 'Farm Operations',
      icon: Wrench,
      agents: [
        { name: 'Task Scheduler', status: 'active' },
        { name: 'Machinery', status: 'active' },
        { name: 'Farm Layout', status: 'active' },
      ]
    },
    {
      title: 'Analytics',
      icon: TrendingUp,
      agents: [
        { name: 'Yield Predictor', status: 'active' },
        { name: 'Profit Optimizer', status: 'active' },
        { name: 'Carbon Tracker', status: 'active' },
      ]
    },
    {
      title: 'Supply Chain',
      icon: Truck,
      agents: [
        { name: 'Market Intelligence', status: 'active' },
        { name: 'Logistics', status: 'active' },
        { name: 'Input Procurement', status: 'active' },
      ]
    },
    {
      title: 'Support',
      icon: Users,
      agents: [
        { name: 'Farmer Coach', status: 'active' },
        { name: 'Compliance', status: 'active' },
        { name: 'Community', status: 'active' },
      ]
    },
  ];

  return (
    <AnimatePresence>
      {isOpen && (
        <SidebarContainer
          isOpen={isOpen}
          initial={{ x: -280 }}
          animate={{ x: 0 }}
          exit={{ x: -280 }}
          transition={{ duration: 0.3, ease: 'easeInOut' }}
        >
          <SidebarHeader>
            <SidebarTitle>Navigation</SidebarTitle>
            <CloseButton
              onClick={onClose}
              whileHover={{ scale: 1.1 }}
              whileTap={{ scale: 0.9 }}
            >
              <X size={16} />
            </CloseButton>
          </SidebarHeader>

          <Navigation>
            <NavSection>
              <SectionTitle>Main</SectionTitle>
              {mainNavItems.map((item) => (
                <NavItem
                  key={item.path}
                  to={item.path}
                  className={location.pathname === item.path ? 'active' : ''}
                >
                  <IconWrapper>
                    <item.icon size={18} />
                  </IconWrapper>
                  {item.label}
                </NavItem>
              ))}
            </NavSection>

            <NavSection>
              <SectionTitle>AI Agents</SectionTitle>
              {agentCategories.map((category, index) => (
                <motion.div
                  key={category.title}
                  initial={{ opacity: 0, y: 20 }}
                  animate={{ opacity: 1, y: 0 }}
                  transition={{ delay: index * 0.1 }}
                >
                  <NavItem to={`/agents?category=${category.title.toLowerCase().replace(' ', '-')}`}>
                    <IconWrapper>
                      <category.icon size={18} />
                    </IconWrapper>
                    {category.title}
                  </NavItem>
                  
                  <AgentGrid>
                    {category.agents.map((agent, agentIndex) => (
                      <AgentItem
                        key={agent.name}
                        initial={{ opacity: 0, x: -20 }}
                        animate={{ opacity: 1, x: 0 }}
                        transition={{ delay: (index * 0.1) + (agentIndex * 0.05) }}
                      >
                        <AgentIcon>🤖</AgentIcon>
                        {agent.name}
                      </AgentItem>
                    ))}
                  </AgentGrid>
                </motion.div>
              ))}
            </NavSection>
          </Navigation>
        </SidebarContainer>
      )}
    </AnimatePresence>
  );
};

export default Sidebar;
