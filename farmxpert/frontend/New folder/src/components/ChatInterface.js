import React, { useState, useRef, useEffect } from 'react';
import styled from 'styled-components';
import { motion, AnimatePresence } from 'framer-motion';
import { useChat } from '../contexts/ChatContext';
import { useAgent } from '../contexts/AgentContext';

const ChatContainer = styled.div`
  display: flex;
  flex-direction: column;
  height: 100%;
  min-height: 600px;
`;

const ChatHeader = styled.div`
  padding: 1.5rem;
  border-bottom: 1px solid #e1e5e9;
  background: white;
  border-radius: 16px 16px 0 0;
`;

const ChatTitle = styled.h2`
  color: #333;
  font-size: 1.3rem;
  font-weight: 600;
  margin-bottom: 0.5rem;
`;

const ChatSubtitle = styled.p`
  color: #666;
  font-size: 0.9rem;
`;

const MessagesContainer = styled.div`
  flex: 1;
  overflow-y: auto;
  padding: 1rem;
  background: #f8fafc;
  display: flex;
  flex-direction: column;
  gap: 1rem;
`;

const Message = styled(motion.div)`
  display: flex;
  gap: 0.75rem;
  align-items: flex-start;
  max-width: 80%;
  ${props => props.type === 'user' && 'align-self: flex-end; flex-direction: row-reverse;'}
`;

const MessageAvatar = styled.div`
  width: 40px;
  height: 40px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 1.2rem;
  flex-shrink: 0;
  background: ${props => {
    if (props.type === 'user') return 'linear-gradient(45deg, #667eea, #764ba2)';
    if (props.type === 'error') return 'linear-gradient(45deg, #f44336, #e91e63)';
    return 'linear-gradient(45deg, #4CAF50, #8BC34A)';
  }};
  color: white;
`;

const MessageContent = styled.div`
  background: ${props => {
    if (props.type === 'user') return 'linear-gradient(45deg, #667eea, #764ba2)';
    if (props.type === 'error') return '#fee';
    return 'white';
  }};
  color: ${props => {
    if (props.type === 'user') return 'white';
    if (props.type === 'error') return '#c33';
    return '#333';
  }};
  padding: 0.75rem 1rem;
  border-radius: 12px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
  border: ${props => props.type === 'error' ? '1px solid #fcc' : 'none'};
`;

const MessageText = styled.p`
  margin: 0;
  line-height: 1.5;
  word-wrap: break-word;
`;

const MessageMeta = styled.div`
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-top: 0.5rem;
  font-size: 0.75rem;
  opacity: 0.7;
`;

const MessageAgent = styled.span`
  font-weight: 500;
`;

const MessageTime = styled.span`
  font-size: 0.7rem;
`;

const Recommendations = styled.div`
  margin-top: 0.75rem;
  padding: 0.75rem;
  background: rgba(76, 175, 80, 0.1);
  border-radius: 8px;
  border-left: 3px solid #4CAF50;
`;

const RecommendationTitle = styled.h4`
  color: #2e7d32;
  font-size: 0.8rem;
  font-weight: 600;
  margin: 0 0 0.5rem 0;
`;

const RecommendationList = styled.ul`
  margin: 0;
  padding-left: 1rem;
  color: #2e7d32;
  font-size: 0.8rem;
`;

const Warnings = styled.div`
  margin-top: 0.75rem;
  padding: 0.75rem;
  background: rgba(255, 152, 0, 0.1);
  border-radius: 8px;
  border-left: 3px solid #ff9800;
`;

const WarningTitle = styled.h4`
  color: #f57c00;
  font-size: 0.8rem;
  font-weight: 600;
  margin: 0 0 0.5rem 0;
`;

const WarningList = styled.ul`
  margin: 0;
  padding-left: 1rem;
  color: #f57c00;
  font-size: 0.8rem;
`;

const InputContainer = styled.div`
  padding: 1.5rem;
  background: white;
  border-top: 1px solid #e1e5e9;
  border-radius: 0 0 16px 16px;
`;

const InputWrapper = styled.div`
  display: flex;
  gap: 0.75rem;
  align-items: flex-end;
`;

const Input = styled.textarea`
  flex: 1;
  padding: 0.75rem 1rem;
  border: 2px solid #e1e5e9;
  border-radius: 12px;
  font-size: 1rem;
  font-family: inherit;
  resize: none;
  min-height: 44px;
  max-height: 120px;
  transition: all 0.2s ease;

  &:focus {
    outline: none;
    border-color: #667eea;
    box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
  }

  &::placeholder {
    color: #999;
  }
`;

const SendButton = styled(motion.button)`
  padding: 0.75rem 1.5rem;
  background: linear-gradient(45deg, #667eea, #764ba2);
  color: white;
  border: none;
  border-radius: 12px;
  font-size: 1rem;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.2s ease;
  display: flex;
  align-items: center;
  gap: 0.5rem;

  &:hover {
    transform: translateY(-1px);
    box-shadow: 0 4px 12px rgba(102, 126, 234, 0.3);
  }

  &:disabled {
    opacity: 0.6;
    cursor: not-allowed;
    transform: none;
  }
`;

const LoadingSpinner = styled.div`
  width: 16px;
  height: 16px;
  border: 2px solid rgba(255, 255, 255, 0.3);
  border-top: 2px solid white;
  border-radius: 50%;
  animation: spin 1s linear infinite;

  @keyframes spin {
    0% { transform: rotate(0deg); }
    100% { transform: rotate(360deg); }
  }
`;

const EmptyState = styled.div`
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  flex: 1;
  color: #666;
  text-align: center;
  padding: 2rem;
`;

const EmptyStateIcon = styled.div`
  font-size: 3rem;
  margin-bottom: 1rem;
  opacity: 0.5;
`;

const EmptyStateTitle = styled.h3`
  color: #333;
  font-size: 1.2rem;
  font-weight: 600;
  margin-bottom: 0.5rem;
`;

const EmptyStateText = styled.p`
  color: #666;
  font-size: 0.9rem;
  max-width: 400px;
  line-height: 1.5;
`;

const QuickActions = styled.div`
  display: flex;
  gap: 0.5rem;
  margin-top: 1rem;
  flex-wrap: wrap;
`;

const QuickActionButton = styled(motion.button)`
  padding: 0.5rem 1rem;
  background: rgba(102, 126, 234, 0.1);
  color: #667eea;
  border: 1px solid rgba(102, 126, 234, 0.2);
  border-radius: 20px;
  font-size: 0.8rem;
  cursor: pointer;
  transition: all 0.2s ease;

  &:hover {
    background: rgba(102, 126, 234, 0.2);
  }
`;

const ChatInterface = ({ selectedAgent, onAgentChange }) => {
  const { messages, loading, sendMessage, parseMessage } = useChat();
  const { getAgentByIndianName } = useAgent();
  const [inputValue, setInputValue] = useState('');
  const [suggestions, setSuggestions] = useState([]);
  const messagesEndRef = useRef(null);
  const inputRef = useRef(null);

  // Auto-scroll to bottom when new messages arrive
  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages]);

  // Quick action suggestions
  const quickActions = [
    "What should I grow this season?",
    "Check my soil health",
    "Weather forecast for my area",
    "Pest and disease diagnosis",
    "Irrigation schedule",
    "Market prices for my crops"
  ];

  const handleInputChange = (e) => {
    const value = e.target.value;
    setInputValue(value);
    
    // Parse for @mentions
    const parsed = parseMessage(value);
    if (parsed.hasMentions) {
      // Show suggestions for mentioned agents
      const agentSuggestions = parsed.mentions.map(mention => 
        getAgentByIndianName(mention)
      ).filter(Boolean);
      setSuggestions(agentSuggestions);
    } else {
      setSuggestions([]);
    }
  };

  const handleKeyPress = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      handleSendMessage();
    }
  };

  const handleSendMessage = async () => {
    if (!inputValue.trim() || loading) return;

    const message = inputValue.trim();
    setInputValue('');
    setSuggestions([]);

    // Check if message contains @mentions
    const parsed = parseMessage(message);
    let targetAgent = selectedAgent;

    if (parsed.hasMentions) {
      // Use the first mentioned agent
      const mentionedAgent = getAgentByIndianName(parsed.mentions[0]);
      if (mentionedAgent) {
        targetAgent = mentionedAgent;
        onAgentChange(mentionedAgent);
      }
    }

    await sendMessage(message, targetAgent);
  };

  const handleQuickAction = (action) => {
    setInputValue(action);
    inputRef.current?.focus();
  };

  const formatTime = (timestamp) => {
    return new Date(timestamp).toLocaleTimeString([], { 
      hour: '2-digit', 
      minute: '2-digit' 
    });
  };

  return (
    <ChatContainer>
      <ChatHeader>
        <ChatTitle>
          {selectedAgent ? `Chat with ${selectedAgent.indian_name}` : 'AI Farming Assistant'}
        </ChatTitle>
        <ChatSubtitle>
          {selectedAgent 
            ? `${selectedAgent.role} - ${selectedAgent.description}`
            : 'Ask me anything about farming, or mention an agent with @ to get specialized help'
          }
        </ChatSubtitle>
      </ChatHeader>

      <MessagesContainer>
        {messages.length === 0 ? (
          <EmptyState>
            <EmptyStateIcon>🌾</EmptyStateIcon>
            <EmptyStateTitle>Welcome to FarmXpert AI</EmptyStateTitle>
            <EmptyStateText>
              Start a conversation by asking a question or selecting an agent above. 
              You can also mention agents directly in your message using @.
            </EmptyStateText>
            <QuickActions>
              {quickActions.map((action, index) => (
                <QuickActionButton
                  key={index}
                  onClick={() => handleQuickAction(action)}
                  whileHover={{ scale: 1.05 }}
                  whileTap={{ scale: 0.95 }}
                >
                  {action}
                </QuickActionButton>
              ))}
            </QuickActions>
          </EmptyState>
        ) : (
          <>
            <AnimatePresence>
              {messages.map((message) => (
                <Message
                  key={message.id}
                  type={message.type}
                  initial={{ opacity: 0, y: 20 }}
                  animate={{ opacity: 1, y: 0 }}
                  exit={{ opacity: 0, y: -20 }}
                  transition={{ duration: 0.3 }}
                >
                  <MessageAvatar type={message.type}>
                    {message.type === 'user' ? '👤' : 
                     message.type === 'error' ? '⚠️' : 
                     message.agent ? getAgentByIndianName(message.agent)?.avatar || '🤖' : '🤖'}
                  </MessageAvatar>
                  <MessageContent type={message.type}>
                    <MessageText>{message.content}</MessageText>
                    <MessageMeta>
                      {message.agent && (
                        <MessageAgent>
                          {getAgentByIndianName(message.agent)?.indian_name || message.agent}
                        </MessageAgent>
                      )}
                      <MessageTime>{formatTime(message.timestamp)}</MessageTime>
                    </MessageMeta>
                    
                    {message.recommendations && message.recommendations.length > 0 && (
                      <Recommendations>
                        <RecommendationTitle>Recommendations:</RecommendationTitle>
                        <RecommendationList>
                          {message.recommendations.map((rec, index) => (
                            <li key={index}>{rec}</li>
                          ))}
                        </RecommendationList>
                      </Recommendations>
                    )}
                    
                    {message.warnings && message.warnings.length > 0 && (
                      <Warnings>
                        <WarningTitle>Warnings:</WarningTitle>
                        <WarningList>
                          {message.warnings.map((warning, index) => (
                            <li key={index}>{warning}</li>
                          ))}
                        </WarningList>
                      </Warnings>
                    )}
                  </MessageContent>
                </Message>
              ))}
            </AnimatePresence>
            <div ref={messagesEndRef} />
          </>
        )}
      </MessagesContainer>

      <InputContainer>
        <InputWrapper>
          <Input
            ref={inputRef}
            value={inputValue}
            onChange={handleInputChange}
            onKeyPress={handleKeyPress}
            placeholder={
              selectedAgent 
                ? `Ask ${selectedAgent.indian_name} anything...`
                : "Type your message here... (use @ to mention an agent)"
            }
            disabled={loading}
            rows={1}
          />
          <SendButton
            onClick={handleSendMessage}
            disabled={!inputValue.trim() || loading}
            whileHover={{ scale: 1.05 }}
            whileTap={{ scale: 0.95 }}
          >
            {loading ? <LoadingSpinner /> : 'Send'}
          </SendButton>
        </InputWrapper>
      </InputContainer>
    </ChatContainer>
  );
};

export default ChatInterface;
