import React, { useState } from 'react';
import styled from 'styled-components';
import { motion, AnimatePresence } from 'framer-motion';
import { useAuth } from '../contexts/AuthContext';

const ProfileContainer = styled.div`
  position: relative;
`;

const ProfileButton = styled(motion.button)`
  display: flex;
  align-items: center;
  gap: 0.5rem;
  background: rgba(255, 255, 255, 0.2);
  border: 1px solid rgba(255, 255, 255, 0.3);
  border-radius: 25px;
  padding: 0.5rem 1rem;
  color: white;
  cursor: pointer;
  transition: all 0.2s ease;

  &:hover {
    background: rgba(255, 255, 255, 0.3);
    transform: translateY(-1px);
  }
`;

const Avatar = styled.div`
  width: 32px;
  height: 32px;
  border-radius: 50%;
  background: linear-gradient(45deg, #4CAF50, #8BC34A);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 0.9rem;
  font-weight: bold;
  color: white;
`;

const UserInfo = styled.div`
  display: flex;
  flex-direction: column;
  align-items: flex-start;
`;

const UserName = styled.span`
  font-size: 0.9rem;
  font-weight: 600;
`;

const UserRole = styled.span`
  font-size: 0.7rem;
  opacity: 0.8;
`;

const Dropdown = styled(motion.div)`
  position: absolute;
  top: 100%;
  right: 0;
  margin-top: 0.5rem;
  background: white;
  border-radius: 12px;
  box-shadow: 0 8px 32px rgba(0, 0, 0, 0.15);
  border: 1px solid rgba(0, 0, 0, 0.1);
  min-width: 200px;
  z-index: 1000;
  overflow: hidden;
`;

const DropdownHeader = styled.div`
  padding: 1rem;
  border-bottom: 1px solid #e1e5e9;
  background: #f8fafc;
`;

const DropdownAvatar = styled.div`
  width: 50px;
  height: 50px;
  border-radius: 50%;
  background: linear-gradient(45deg, #4CAF50, #8BC34A);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 1.2rem;
  font-weight: bold;
  color: white;
  margin-bottom: 0.5rem;
`;

const DropdownName = styled.h3`
  color: #333;
  font-size: 1rem;
  font-weight: 600;
  margin: 0 0 0.25rem 0;
`;

const DropdownEmail = styled.p`
  color: #666;
  font-size: 0.8rem;
  margin: 0;
`;

const DropdownMenu = styled.div`
  padding: 0.5rem 0;
`;

const MenuItem = styled(motion.button)`
  width: 100%;
  padding: 0.75rem 1rem;
  border: none;
  background: none;
  color: #333;
  text-align: left;
  cursor: pointer;
  transition: all 0.2s ease;
  display: flex;
  align-items: center;
  gap: 0.5rem;
  font-size: 0.9rem;

  &:hover {
    background: #f8fafc;
  }

  &:disabled {
    opacity: 0.5;
    cursor: not-allowed;
  }
`;

const LogoutButton = styled(MenuItem)`
  color: #f44336;
  border-top: 1px solid #e1e5e9;

  &:hover {
    background: #fee;
  }
`;

const Modal = styled(motion.div)`
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(0, 0, 0, 0.5);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 2000;
  padding: 2rem;
`;

const ModalContent = styled(motion.div)`
  background: white;
  border-radius: 16px;
  padding: 2rem;
  max-width: 500px;
  width: 100%;
  max-height: 80vh;
  overflow-y: auto;
`;

const ModalHeader = styled.div`
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 1.5rem;
`;

const ModalTitle = styled.h2`
  color: #333;
  font-size: 1.5rem;
  font-weight: 600;
  margin: 0;
`;

const CloseButton = styled.button`
  background: none;
  border: none;
  font-size: 1.5rem;
  color: #666;
  cursor: pointer;
  padding: 0.5rem;
  border-radius: 50%;
  transition: all 0.2s ease;

  &:hover {
    background: #f8fafc;
    color: #333;
  }
`;

const Form = styled.form`
  display: flex;
  flex-direction: column;
  gap: 1rem;
`;

const FormGroup = styled.div`
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
`;

const Label = styled.label`
  color: #333;
  font-weight: 500;
  font-size: 0.9rem;
`;

const Input = styled.input`
  padding: 0.75rem 1rem;
  border: 2px solid #e1e5e9;
  border-radius: 8px;
  font-size: 1rem;
  transition: all 0.2s ease;

  &:focus {
    outline: none;
    border-color: #667eea;
    box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
  }

  &:disabled {
    background: #f8fafc;
    color: #666;
  }
`;

const Button = styled(motion.button)`
  padding: 0.75rem 1.5rem;
  background: linear-gradient(45deg, #667eea, #764ba2);
  color: white;
  border: none;
  border-radius: 8px;
  font-size: 1rem;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.2s ease;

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

const ErrorMessage = styled.div`
  background: #fee;
  color: #c33;
  padding: 0.75rem 1rem;
  border-radius: 8px;
  border: 1px solid #fcc;
  font-size: 0.9rem;
  margin-bottom: 1rem;
`;

const SuccessMessage = styled.div`
  background: #efe;
  color: #3c3;
  padding: 0.75rem 1rem;
  border-radius: 8px;
  border: 1px solid #cfc;
  font-size: 0.9rem;
  margin-bottom: 1rem;
`;

const UserProfile = () => {
  const { user, logout, updateProfile, changePassword } = useAuth();
  const [dropdownOpen, setDropdownOpen] = useState(false);
  const [modalOpen, setModalOpen] = useState(false);
  const [modalType, setModalType] = useState('profile');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [success, setSuccess] = useState('');
  
  const [profileData, setProfileData] = useState({
    full_name: user?.full_name || '',
    email: user?.email || '',
    phone: user?.phone || ''
  });
  
  const [passwordData, setPasswordData] = useState({
    old_password: '',
    new_password: '',
    confirm_password: ''
  });

  const handleProfileUpdate = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError('');
    setSuccess('');

    try {
      const result = await updateProfile(profileData);
      if (result.success) {
        setSuccess('Profile updated successfully!');
        setTimeout(() => {
          setModalOpen(false);
          setSuccess('');
        }, 2000);
      } else {
        setError(result.error);
      }
    } catch (err) {
      setError('An unexpected error occurred');
    } finally {
      setLoading(false);
    }
  };

  const handlePasswordChange = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError('');
    setSuccess('');

    if (passwordData.new_password !== passwordData.confirm_password) {
      setError('New passwords do not match');
      setLoading(false);
      return;
    }

    try {
      const result = await changePassword(passwordData.old_password, passwordData.new_password);
      if (result.success) {
        setSuccess('Password changed successfully!');
        setPasswordData({ old_password: '', new_password: '', confirm_password: '' });
        setTimeout(() => {
          setModalOpen(false);
          setSuccess('');
        }, 2000);
      } else {
        setError(result.error);
      }
    } catch (err) {
      setError('An unexpected error occurred');
    } finally {
      setLoading(false);
    }
  };

  const handleLogout = async () => {
    await logout();
    setDropdownOpen(false);
  };

  const openModal = (type) => {
    setModalType(type);
    setModalOpen(true);
    setError('');
    setSuccess('');
    setDropdownOpen(false);
  };

  const getInitials = (name) => {
    return name
      .split(' ')
      .map(word => word[0])
      .join('')
      .toUpperCase()
      .slice(0, 2);
  };

  return (
    <ProfileContainer>
      <ProfileButton
        onClick={() => setDropdownOpen(!dropdownOpen)}
        whileHover={{ scale: 1.05 }}
        whileTap={{ scale: 0.95 }}
      >
        <Avatar>{getInitials(user?.full_name || 'User')}</Avatar>
        <UserInfo>
          <UserName>{user?.full_name || 'User'}</UserName>
          <UserRole>Farmer</UserRole>
        </UserInfo>
      </ProfileButton>

      <AnimatePresence>
        {dropdownOpen && (
          <Dropdown
            initial={{ opacity: 0, y: -10, scale: 0.95 }}
            animate={{ opacity: 1, y: 0, scale: 1 }}
            exit={{ opacity: 0, y: -10, scale: 0.95 }}
            transition={{ duration: 0.2 }}
          >
            <DropdownHeader>
              <DropdownAvatar>{getInitials(user?.full_name || 'User')}</DropdownAvatar>
              <DropdownName>{user?.full_name || 'User'}</DropdownName>
              <DropdownEmail>{user?.email || 'user@example.com'}</DropdownEmail>
            </DropdownHeader>
            
            <DropdownMenu>
              <MenuItem
                onClick={() => openModal('profile')}
                whileHover={{ x: 5 }}
              >
                👤 Edit Profile
              </MenuItem>
              <MenuItem
                onClick={() => openModal('password')}
                whileHover={{ x: 5 }}
              >
                🔒 Change Password
              </MenuItem>
              <LogoutButton
                onClick={handleLogout}
                whileHover={{ x: 5 }}
              >
                🚪 Logout
              </LogoutButton>
            </DropdownMenu>
          </Dropdown>
        )}
      </AnimatePresence>

      <AnimatePresence>
        {modalOpen && (
          <Modal
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            exit={{ opacity: 0 }}
            onClick={() => setModalOpen(false)}
          >
            <ModalContent
              initial={{ opacity: 0, scale: 0.9, y: 20 }}
              animate={{ opacity: 1, scale: 1, y: 0 }}
              exit={{ opacity: 0, scale: 0.9, y: 20 }}
              onClick={(e) => e.stopPropagation()}
            >
              <ModalHeader>
                <ModalTitle>
                  {modalType === 'profile' ? 'Edit Profile' : 'Change Password'}
                </ModalTitle>
                <CloseButton onClick={() => setModalOpen(false)}>×</CloseButton>
              </ModalHeader>

              {error && <ErrorMessage>{error}</ErrorMessage>}
              {success && <SuccessMessage>{success}</SuccessMessage>}

              {modalType === 'profile' ? (
                <Form onSubmit={handleProfileUpdate}>
                  <FormGroup>
                    <Label htmlFor="full_name">Full Name</Label>
                    <Input
                      type="text"
                      id="full_name"
                      value={profileData.full_name}
                      onChange={(e) => setProfileData(prev => ({ ...prev, full_name: e.target.value }))}
                      disabled={loading}
                    />
                  </FormGroup>
                  
                  <FormGroup>
                    <Label htmlFor="email">Email</Label>
                    <Input
                      type="email"
                      id="email"
                      value={profileData.email}
                      onChange={(e) => setProfileData(prev => ({ ...prev, email: e.target.value }))}
                      disabled={loading}
                    />
                  </FormGroup>
                  
                  <FormGroup>
                    <Label htmlFor="phone">Phone</Label>
                    <Input
                      type="tel"
                      id="phone"
                      value={profileData.phone}
                      onChange={(e) => setProfileData(prev => ({ ...prev, phone: e.target.value }))}
                      disabled={loading}
                    />
                  </FormGroup>
                  
                  <Button
                    type="submit"
                    disabled={loading}
                    whileHover={{ scale: 1.02 }}
                    whileTap={{ scale: 0.98 }}
                  >
                    {loading ? 'Updating...' : 'Update Profile'}
                  </Button>
                </Form>
              ) : (
                <Form onSubmit={handlePasswordChange}>
                  <FormGroup>
                    <Label htmlFor="old_password">Current Password</Label>
                    <Input
                      type="password"
                      id="old_password"
                      value={passwordData.old_password}
                      onChange={(e) => setPasswordData(prev => ({ ...prev, old_password: e.target.value }))}
                      disabled={loading}
                    />
                  </FormGroup>
                  
                  <FormGroup>
                    <Label htmlFor="new_password">New Password</Label>
                    <Input
                      type="password"
                      id="new_password"
                      value={passwordData.new_password}
                      onChange={(e) => setPasswordData(prev => ({ ...prev, new_password: e.target.value }))}
                      disabled={loading}
                    />
                  </FormGroup>
                  
                  <FormGroup>
                    <Label htmlFor="confirm_password">Confirm New Password</Label>
                    <Input
                      type="password"
                      id="confirm_password"
                      value={passwordData.confirm_password}
                      onChange={(e) => setPasswordData(prev => ({ ...prev, confirm_password: e.target.value }))}
                      disabled={loading}
                    />
                  </FormGroup>
                  
                  <Button
                    type="submit"
                    disabled={loading}
                    whileHover={{ scale: 1.02 }}
                    whileTap={{ scale: 0.98 }}
                  >
                    {loading ? 'Changing...' : 'Change Password'}
                  </Button>
                </Form>
              )}
            </ModalContent>
          </Modal>
        )}
      </AnimatePresence>
    </ProfileContainer>
  );
};

export default UserProfile;
