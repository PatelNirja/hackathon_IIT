import React, { useState } from 'react';
import styled from 'styled-components';
import { motion } from 'framer-motion';
import { 
  Settings as SettingsIcon, 
  User, 
  Bell, 
  Shield, 
  Database,
  Globe,
  Key,
  Save,
  Eye,
  EyeOff
} from 'lucide-react';

const SettingsContainer = styled(motion.div)`
  padding-top: 2rem;
`;

const Header = styled.div`
  margin-bottom: 2rem;
`;

const Title = styled.h1`
  font-size: 2rem;
  font-weight: 700;
  color: #1e293b;
  margin-bottom: 0.5rem;
`;

const Subtitle = styled.p`
  color: #64748b;
  font-size: 1.1rem;
`;

const SettingsGrid = styled.div`
  display: grid;
  grid-template-columns: 1fr 2fr;
  gap: 2rem;
  
  @media (max-width: 768px) {
    grid-template-columns: 1fr;
  }
`;

const SettingsNav = styled.div`
  background: white;
  border-radius: 16px;
  padding: 1.5rem;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
  border: 1px solid #e2e8f0;
  height: fit-content;
`;

const NavItem = styled(motion.button).withConfig({
  shouldForwardProp: (prop) => prop !== 'active',
})`
  width: 100%;
  display: flex;
  align-items: center;
  gap: 0.75rem;
  padding: 0.75rem 1rem;
  border: none;
  background: ${props => props.active ? '#f8fafc' : 'transparent'};
  color: ${props => props.active ? '#1e293b' : '#64748b'};
  border-radius: 8px;
  cursor: pointer;
  text-align: left;
  transition: all 0.2s ease;
  margin-bottom: 0.5rem;
  
  &:hover {
    background: #f8fafc;
    color: #1e293b;
  }
`;

const SettingsContent = styled.div`
  background: white;
  border-radius: 16px;
  padding: 2rem;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
  border: 1px solid #e2e8f0;
`;

const SectionTitle = styled.h2`
  font-size: 1.5rem;
  font-weight: 600;
  color: #1e293b;
  margin-bottom: 1.5rem;
`;

const FormGroup = styled.div`
  margin-bottom: 1.5rem;
`;

const Label = styled.label`
  display: block;
  font-size: 0.875rem;
  font-weight: 500;
  color: #374151;
  margin-bottom: 0.5rem;
`;

const Input = styled.input`
  width: 100%;
  padding: 0.75rem 1rem;
  border: 1px solid #e2e8f0;
  border-radius: 8px;
  font-size: 0.875rem;
  transition: all 0.2s ease;
  
  &:focus {
    outline: none;
    border-color: #667eea;
    box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
  }
`;

const TextArea = styled.textarea`
  width: 100%;
  padding: 0.75rem 1rem;
  border: 1px solid #e2e8f0;
  border-radius: 8px;
  font-size: 0.875rem;
  resize: vertical;
  min-height: 100px;
  transition: all 0.2s ease;
  
  &:focus {
    outline: none;
    border-color: #667eea;
    box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
  }
`;

const Select = styled.select`
  width: 100%;
  padding: 0.75rem 1rem;
  border: 1px solid #e2e8f0;
  border-radius: 8px;
  font-size: 0.875rem;
  background: white;
  transition: all 0.2s ease;
  
  &:focus {
    outline: none;
    border-color: #667eea;
    box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
  }
`;

const Checkbox = styled.input`
  margin-right: 0.5rem;
`;

const CheckboxLabel = styled.label`
  display: flex;
  align-items: center;
  font-size: 0.875rem;
  color: #374151;
  cursor: pointer;
`;

const Button = styled(motion.button)`
  padding: 0.75rem 1.5rem;
  border: none;
  border-radius: 8px;
  font-size: 0.875rem;
  font-weight: 500;
  cursor: pointer;
  transition: all 0.2s ease;
  
  &.primary {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    color: white;
    
    &:hover {
      transform: scale(1.02);
    }
  }
  
  &.secondary {
    background: #f8fafc;
    color: #64748b;
    border: 1px solid #e2e8f0;
    
    &:hover {
      background: #f1f5f9;
    }
  }
`;

const ButtonGroup = styled.div`
  display: flex;
  gap: 1rem;
  margin-top: 2rem;
`;

const PasswordInput = styled.div`
  position: relative;
`;

const PasswordToggle = styled.button`
  position: absolute;
  right: 0.75rem;
  top: 50%;
  transform: translateY(-50%);
  background: none;
  border: none;
  color: #64748b;
  cursor: pointer;
  padding: 0.25rem;
  
  &:hover {
    color: #1e293b;
  }
`;

const Settings = () => {
  const [activeSection, setActiveSection] = useState('profile');
  const [showPassword, setShowPassword] = useState(false);
  const [settings, setSettings] = useState({
    profile: {
      name: 'John Farmer',
      email: 'john@farmxpert.com',
      phone: '+91 98765 43210',
      location: 'ahmedabad, India',
      farmSize: '5 acres',
      experience: '10 years'
    },
    notifications: {
      emailAlerts: true,
      smsAlerts: false,
      weatherUpdates: true,
      marketUpdates: true,
      pestAlerts: true,
      maintenanceReminders: true
    },
    api: {
      geminiApiKey: 'AIzaSyDNLC3g_fUV8mbQakmVFmQR1rbregFmKyM',
      weatherApiKey: '',
      marketApiKey: ''
    },
    system: {
      language: 'en',
      timezone: 'Asia/Kolkata',
      units: 'metric',
      autoBackup: true,
      dataRetention: '1 year'
    }
  });

  const navItems = [
    { id: 'profile', label: 'Profile', icon: User },
    { id: 'notifications', label: 'Notifications', icon: Bell },
    { id: 'api', label: 'API Keys', icon: Key },
    { id: 'system', label: 'System', icon: SettingsIcon },
    { id: 'privacy', label: 'Privacy', icon: Shield },
    { id: 'data', label: 'Data Management', icon: Database }
  ];

  const handleInputChange = (section, field, value) => {
    setSettings(prev => ({
      ...prev,
      [section]: {
        ...prev[section],
        [field]: value
      }
    }));
  };

  const handleSave = () => {
    // Save settings logic here
    console.log('Saving settings:', settings);
  };

  const renderProfileSettings = () => (
    <>
      <FormGroup>
        <Label>Full Name</Label>
        <Input
          type="text"
          value={settings.profile.name}
          onChange={(e) => handleInputChange('profile', 'name', e.target.value)}
        />
      </FormGroup>
      
      <FormGroup>
        <Label>Email</Label>
        <Input
          type="email"
          value={settings.profile.email}
          onChange={(e) => handleInputChange('profile', 'email', e.target.value)}
        />
      </FormGroup>
      
      <FormGroup>
        <Label>Phone</Label>
        <Input
          type="tel"
          value={settings.profile.phone}
          onChange={(e) => handleInputChange('profile', 'phone', e.target.value)}
        />
      </FormGroup>
      
      <FormGroup>
        <Label>Location</Label>
        <Input
          type="text"
          value={settings.profile.location}
          onChange={(e) => handleInputChange('profile', 'location', e.target.value)}
        />
      </FormGroup>
      
      <FormGroup>
        <Label>Farm Size</Label>
        <Input
          type="text"
          value={settings.profile.farmSize}
          onChange={(e) => handleInputChange('profile', 'farmSize', e.target.value)}
        />
      </FormGroup>
      
      <FormGroup>
        <Label>Farming Experience</Label>
        <Input
          type="text"
          value={settings.profile.experience}
          onChange={(e) => handleInputChange('profile', 'experience', e.target.value)}
        />
      </FormGroup>
    </>
  );

  const renderNotificationSettings = () => (
    <>
      <FormGroup>
        <CheckboxLabel>
          <Checkbox
            type="checkbox"
            checked={settings.notifications.emailAlerts}
            onChange={(e) => handleInputChange('notifications', 'emailAlerts', e.target.checked)}
          />
          Email Alerts
        </CheckboxLabel>
      </FormGroup>
      
      <FormGroup>
        <CheckboxLabel>
          <Checkbox
            type="checkbox"
            checked={settings.notifications.smsAlerts}
            onChange={(e) => handleInputChange('notifications', 'smsAlerts', e.target.checked)}
          />
          SMS Alerts
        </CheckboxLabel>
      </FormGroup>
      
      <FormGroup>
        <CheckboxLabel>
          <Checkbox
            type="checkbox"
            checked={settings.notifications.weatherUpdates}
            onChange={(e) => handleInputChange('notifications', 'weatherUpdates', e.target.checked)}
          />
          Weather Updates
        </CheckboxLabel>
      </FormGroup>
      
      <FormGroup>
        <CheckboxLabel>
          <Checkbox
            type="checkbox"
            checked={settings.notifications.marketUpdates}
            onChange={(e) => handleInputChange('notifications', 'marketUpdates', e.target.checked)}
          />
          Market Updates
        </CheckboxLabel>
      </FormGroup>
      
      <FormGroup>
        <CheckboxLabel>
          <Checkbox
            type="checkbox"
            checked={settings.notifications.pestAlerts}
            onChange={(e) => handleInputChange('notifications', 'pestAlerts', e.target.checked)}
          />
          Pest & Disease Alerts
        </CheckboxLabel>
      </FormGroup>
      
      <FormGroup>
        <CheckboxLabel>
          <Checkbox
            type="checkbox"
            checked={settings.notifications.maintenanceReminders}
            onChange={(e) => handleInputChange('notifications', 'maintenanceReminders', e.target.checked)}
          />
          Maintenance Reminders
        </CheckboxLabel>
      </FormGroup>
    </>
  );

  const renderApiSettings = () => (
    <>
      <FormGroup>
        <Label>Gemini API Key</Label>
        <PasswordInput>
          <Input
            type={showPassword ? 'text' : 'password'}
            value={settings.api.geminiApiKey}
            onChange={(e) => handleInputChange('api', 'geminiApiKey', e.target.value)}
          />
          <PasswordToggle onClick={() => setShowPassword(!showPassword)}>
            {showPassword ? <EyeOff size={16} /> : <Eye size={16} />}
          </PasswordToggle>
        </PasswordInput>
      </FormGroup>
      
      <FormGroup>
        <Label>Weather API Key</Label>
        <Input
          type="password"
          value={settings.api.weatherApiKey}
          onChange={(e) => handleInputChange('api', 'weatherApiKey', e.target.value)}
          placeholder="Enter your weather API key"
        />
      </FormGroup>
      
      <FormGroup>
        <Label>Market Data API Key</Label>
        <Input
          type="password"
          value={settings.api.marketApiKey}
          onChange={(e) => handleInputChange('api', 'marketApiKey', e.target.value)}
          placeholder="Enter your market data API key"
        />
      </FormGroup>
    </>
  );

  const renderSystemSettings = () => (
    <>
      <FormGroup>
        <Label>Language</Label>
        <Select
          value={settings.system.language}
          onChange={(e) => handleInputChange('system', 'language', e.target.value)}
        >
          <option value="en">English</option>
          <option value="hi">Hindi</option>
          <option value="pa">ahmedabadi</option>
        </Select>
      </FormGroup>
      
      <FormGroup>
        <Label>Timezone</Label>
        <Select
          value={settings.system.timezone}
          onChange={(e) => handleInputChange('system', 'timezone', e.target.value)}
        >
          <option value="Asia/Kolkata">Asia/Kolkata</option>
          <option value="Asia/Dubai">Asia/Dubai</option>
          <option value="UTC">UTC</option>
        </Select>
      </FormGroup>
      
      <FormGroup>
        <Label>Units</Label>
        <Select
          value={settings.system.units}
          onChange={(e) => handleInputChange('system', 'units', e.target.value)}
        >
          <option value="metric">Metric</option>
          <option value="imperial">Imperial</option>
        </Select>
      </FormGroup>
      
      <FormGroup>
        <CheckboxLabel>
          <Checkbox
            type="checkbox"
            checked={settings.system.autoBackup}
            onChange={(e) => handleInputChange('system', 'autoBackup', e.target.checked)}
          />
          Automatic Data Backup
        </CheckboxLabel>
      </FormGroup>
      
      <FormGroup>
        <Label>Data Retention Period</Label>
        <Select
          value={settings.system.dataRetention}
          onChange={(e) => handleInputChange('system', 'dataRetention', e.target.value)}
        >
          <option value="6 months">6 months</option>
          <option value="1 year">1 year</option>
          <option value="2 years">2 years</option>
          <option value="indefinite">Indefinite</option>
        </Select>
      </FormGroup>
    </>
  );

  const renderContent = () => {
    switch (activeSection) {
      case 'profile':
        return renderProfileSettings();
      case 'notifications':
        return renderNotificationSettings();
      case 'api':
        return renderApiSettings();
      case 'system':
        return renderSystemSettings();
      case 'privacy':
        return (
          <div>
            <p>Privacy settings will be implemented here.</p>
          </div>
        );
      case 'data':
        return (
          <div>
            <p>Data management settings will be implemented here.</p>
          </div>
        );
      default:
        return renderProfileSettings();
    }
  };

  return (
    <SettingsContainer
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.5 }}
    >
      <Header>
        <Title>Settings</Title>
        <Subtitle>
          Manage your account preferences and system configuration
        </Subtitle>
      </Header>

      <SettingsGrid>
        <SettingsNav>
          {navItems.map((item, index) => (
            <NavItem
              key={item.id}
              active={activeSection === item.id}
              onClick={() => setActiveSection(item.id)}
              initial={{ opacity: 0, x: -20 }}
              animate={{ opacity: 1, x: 0 }}
              transition={{ duration: 0.3, delay: index * 0.1 }}
              whileHover={{ x: 4 }}
            >
              <item.icon size={18} />
              {item.label}
            </NavItem>
          ))}
        </SettingsNav>

        <SettingsContent>
          <SectionTitle>
            {navItems.find(item => item.id === activeSection)?.label}
          </SectionTitle>
          
          <motion.div
            key={activeSection}
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.3 }}
          >
            {renderContent()}
          </motion.div>

          <ButtonGroup>
            <Button
              className="primary"
              onClick={handleSave}
              whileHover={{ scale: 1.02 }}
              whileTap={{ scale: 0.98 }}
            >
              <Save size={16} style={{ marginRight: '0.5rem' }} />
              Save Changes
            </Button>
            <Button
              className="secondary"
              whileHover={{ scale: 1.02 }}
              whileTap={{ scale: 0.98 }}
            >
              Cancel
            </Button>
          </ButtonGroup>
        </SettingsContent>
      </SettingsGrid>
    </SettingsContainer>
  );
};

export default Settings;
