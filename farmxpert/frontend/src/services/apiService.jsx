// API Service for fetching real data from FarmXpert backend
import axios from 'axios';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000/api';

// Create axios instance with default config
const apiClient = axios.create({
  baseURL: API_BASE_URL,
  timeout: 10000,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Add request interceptor for auth tokens if needed
apiClient.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('authToken');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Add response interceptor for error handling
apiClient.interceptors.response.use(
  (response) => response,
  (error) => {
    console.error('API Error:', error.response?.data || error.message);
    return Promise.reject(error);
  }
);

// Farm Data API
export const farmAPI = {
  // Get farm details
  getFarm: async (farmId) => {
    try {
      // Mock data for now - replace with real API call when backend is ready
      return {
        id: farmId,
        name: "Krishna farm",
        location: "Ahmedabad, Gujarat",
        size_acres: 15,
        owner: "Krishna Patel",
        established: "2020",
        soil_type: "Loamy",
        irrigation_type: "Drip",
        status: "active"
      };
    } catch (error) {
      console.error('Error fetching farm data:', error);
      throw error;
    }
  },

  // Get farm summary
  getFarmSummary: async (farmId) => {
    try {
      // Mock data for now - replace with real API call when backend is ready
      return {
        total_crops: 8,
        active_tasks: 12,
        completed_tasks: 45,
        soil_health_score: 85,
        weather_alert: false,
        last_updated: new Date().toISOString()
      };
    } catch (error) {
      console.error('Error fetching farm summary:', error);
      throw error;
    }
  },

  // Get farm tasks
  getFarmTasks: async (farmId, status = null) => {
    try {
      const params = status ? { status } : {};
      const response = await apiClient.get(`/farms/${farmId}/tasks`, { params });
      return response.data;
    } catch (error) {
      console.error('Error fetching farm tasks:', error);
      throw error;
    }
  },

  // Get farm crops
  getFarmCrops: async (farmId, status = null) => {
    try {
      const params = status ? { status } : {};
      const response = await apiClient.get(`/farms/${farmId}/crops`, { params });
      return response.data;
    } catch (error) {
      console.error('Error fetching farm crops:', error);
      throw error;
    }
  },

  // Get soil tests
  getSoilTests: async (farmId) => {
    try {
      const response = await apiClient.get(`/farms/${farmId}/soil-tests`);
      return response.data;
    } catch (error) {
      console.error('Error fetching soil tests:', error);
      throw error;
    }
  },
};

// Agent Data API
export const agentAPI = {
  // Get all agents
  getAllAgents: async () => {
    try {
      // Mock data for now - replace with real API call when backend is ready
      return {
        agents: [
          // Crop Planning & Growth Agents
          { name: 'crop_selector', status: 'active', category: 'crop_planning', displayName: 'Crop Selector' },
          { name: 'seed_selection', status: 'active', category: 'crop_planning', displayName: 'Seed Selection' },
          { name: 'soil_health', status: 'active', category: 'crop_planning', displayName: 'Soil Health' },
          { name: 'fertilizer_advisor', status: 'active', category: 'crop_planning', displayName: 'Fertilizer Advisor' },
          { name: 'irrigation_planner', status: 'active', category: 'crop_planning', displayName: 'Irrigation Planner' },
          { name: 'pest_diagnostic', status: 'active', category: 'crop_planning', displayName: 'Pest & Disease Diagnostic' },
          { name: 'weather_watcher', status: 'active', category: 'crop_planning', displayName: 'Weather Watcher' },
          { name: 'growth_monitor', status: 'active', category: 'crop_planning', displayName: 'Growth Stage Monitor' },
          
          // Farm Operations & Automation Agents
          { name: 'task_scheduler', status: 'active', category: 'farm_operations', displayName: 'Task Scheduler' },
          { name: 'machinery_manager', status: 'active', category: 'farm_operations', displayName: 'Machinery & Equipment' },
          { name: 'drone_commander', status: 'processing', category: 'farm_operations', displayName: 'Drone Command' },
          { name: 'layout_mapper', status: 'active', category: 'farm_operations', displayName: 'Farm Layout & Mapping' },
          { name: 'harvest_optimizer', status: 'active', category: 'farm_operations', displayName: 'Harvest Optimizer' },
          { name: 'storage_manager', status: 'active', category: 'farm_operations', displayName: 'Storage Manager' },
          { name: 'logistics_coordinator', status: 'active', category: 'farm_operations', displayName: 'Logistics Coordinator' },
          
          // Analytics & Intelligence Agents
          { name: 'yield_predictor', status: 'active', category: 'analytics', displayName: 'Yield Predictor' },
          { name: 'profit_optimizer', status: 'active', category: 'analytics', displayName: 'Profit Optimization' },
          { name: 'sustainability_tracker', status: 'active', category: 'analytics', displayName: 'Carbon & Sustainability' },
          { name: 'market_intelligence', status: 'active', category: 'analytics', displayName: 'Market Intelligence' },
          { name: 'risk_assessor', status: 'active', category: 'analytics', displayName: 'Risk Assessor' },
          { name: 'climate_analyzer', status: 'active', category: 'analytics', displayName: 'Climate Analyzer' },
          
          // Specialized Agents
          { name: 'organic_certifier', status: 'active', category: 'certification', displayName: 'Organic Certifier' },
          { name: 'quality_controller', status: 'active', category: 'quality', displayName: 'Quality Controller' },
          { name: 'compliance_monitor', status: 'active', category: 'compliance', displayName: 'Compliance Monitor' },
          { name: 'research_assistant', status: 'active', category: 'research', displayName: 'Research Assistant' }
        ]
      };
    } catch (error) {
      console.error('Error fetching agents:', error);
      throw error;
    }
  },

  // Get agent categories
  getAgentCategories: async () => {
    try {
      // Mock data for now - replace with real API call when backend is ready
      return {
        categories: [
          {
            name: 'crop_planning',
            title: 'CROP PLANNING & GROWTH',
            icon: '🌾',
            agents: ['crop_selector', 'soil_health', 'fertilizer_advisor', 'irrigation_planner', 'pest_diagnostic', 'weather_watcher', 'growth_monitor']
          },
          {
            name: 'farm_operations',
            title: 'FARM OPERATIONS & AUTOMATION',
            icon: '🚜',
            agents: ['task_scheduler', 'machinery_manager', 'drone_commander', 'layout_mapper']
          },
          {
            name: 'analytics',
            title: 'ANALYTICS',
            icon: '📊',
            agents: ['yield_predictor', 'profit_optimizer', 'sustainability_tracker']
          }
        ]
      };
    } catch (error) {
      console.error('Error fetching agent categories:', error);
      throw error;
    }
  },

  // Get agent details
  getAgentDetails: async (agentName) => {
    try {
      const response = await apiClient.get(`/agents/${agentName}`);
      return response.data;
    } catch (error) {
      console.error('Error fetching agent details:', error);
      throw error;
    }
  },

  // Get available agents from super agent
  getAvailableAgents: async () => {
    try {
      const response = await apiClient.get('/super-agent/agents');
      return response.data;
    } catch (error) {
      console.error('Error fetching available agents:', error);
      throw error;
    }
  },
};

// System Status API
export const systemAPI = {
  // Get system status
  getSystemStatus: async () => {
    // For now, always return offline mode to avoid API calls
    // This can be changed when backend is available
    return {
      status: 'offline',
      agents: {
        active: 0,
        total: 16,
        processing: 0
      },
      system: {
        uptime: '0h 0m',
        last_update: new Date().toISOString(),
        health: 'degraded'
      },
      message: 'Backend server is not running. Using offline mode.'
    };
  },

  // Get health check
  getHealthCheck: async () => {
    // For now, always return offline mode to avoid API calls
    return {
      status: 'offline',
      health: 'degraded',
      timestamp: new Date().toISOString(),
      message: 'Backend server is not running. Using offline mode.'
    };
  },

  // Get real-time status
  getRealtimeStatus: async () => {
    // For now, always return offline mode to avoid API calls
    return {
      status: 'offline',
      agents: [],
      system: {
        cpu: 0,
        memory: 0,
        disk: 0
      },
      message: 'Backend server is not running. Using offline mode.'
    };
  },
};

// Weather API (placeholder - would integrate with real weather service)
export const weatherAPI = {
  // Get weather data for location
  getWeatherData: async (location) => {
    try {
      // This would integrate with a real weather API
      // For now, return mock data that matches the expected format
      return {
        temperature: 27,
        condition: 'Partly Cloudy',
        humidity: 85,
        wind_speed: 15,
        precipitation: 0,
        forecast: [
          { date: 'Today', temp: 27, condition: 'Partly Cloudy', precipitation: 0 },
          { date: 'Tomorrow', temp: 25, condition: 'Rain', precipitation: 15 },
          { date: 'Day After', temp: 23, condition: 'Heavy Rain', precipitation: 25 }
        ]
      };
    } catch (error) {
      console.error('Error fetching weather data:', error);
      throw error;
    }
  },
};

// Combined data service
export const dataService = {
  // Get dashboard data
  getDashboardData: async (farmId = 1) => {
    // For now, always return mock data to avoid API calls
    // This can be changed when backend is available
    return {
      farm: {
        id: farmId,
        name: "Krishna farm",
        location: "Ahmedabad, Gujarat",
        size_acres: 15,
        owner: "Krishna Patel",
        established: "2020",
        soil_type: "Loamy",
        irrigation_type: "Drip",
        status: "active"
      },
      summary: {
        total_crops: 8,
        active_tasks: 12,
        completed_tasks: 45,
        soil_health_score: 85,
        weather_alert: false,
        last_updated: new Date().toISOString()
      },
      system: {
        status: 'offline',
        message: 'Backend server is not running. Using offline mode.'
      },
      weather: {
        temperature: 27,
        condition: 'Partly Cloudy',
        humidity: 85,
        wind_speed: 15,
        precipitation: 0
      }
    };
  },

  // Get agent status data
  getAgentStatusData: async () => {
    // For now, always return mock data to avoid API calls
    // This can be changed when backend is available
    return {
      agents: [],
      categories: [],
      system: {
        status: 'offline',
        message: 'Backend server is not running. Using offline mode.'
      },
      realtime: {
        status: 'offline',
        message: 'Backend server is not running. Using offline mode.'
      }
    };
  },
};

export default {
  farmAPI,
  agentAPI,
  systemAPI,
  weatherAPI,
  dataService
};
