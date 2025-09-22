import React from 'react';
import styled from 'styled-components';
import { motion } from 'framer-motion';
import { 
  BarChart3, 
  TrendingUp, 
  TrendingDown,
  DollarSign,
  Droplets,
  Sun,
  Wind
} from 'lucide-react';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, BarChart, Bar, PieChart, Pie, Cell } from 'recharts';

const AnalyticsContainer = styled(motion.div)`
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

const StatsGrid = styled.div`
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 1.5rem;
  margin-bottom: 2rem;
`;

const StatCard = styled(motion.div)`
  background: white;
  border-radius: 16px;
  padding: 1.5rem;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
  border: 1px solid #e2e8f0;
`;

const StatHeader = styled.div`
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 1rem;
`;

const StatTitle = styled.h3`
  font-size: 0.875rem;
  font-weight: 600;
  color: #64748b;
  text-transform: uppercase;
  letter-spacing: 0.05em;
`;

const StatIcon = styled.div`
  width: 40px;
  height: 40px;
  border-radius: 10px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: ${props => props.bgColor || '#f1f5f9'};
  color: ${props => props.color || '#64748b'};
`;

const StatValue = styled.div`
  font-size: 2rem;
  font-weight: 700;
  color: #1e293b;
  margin-bottom: 0.25rem;
`;

const StatChange = styled.div`
  font-size: 0.875rem;
  color: ${props => props.positive ? '#10b981' : '#ef4444'};
  display: flex;
  align-items: center;
  gap: 0.25rem;
`;

const ChartsGrid = styled.div`
  display: grid;
  grid-template-columns: 2fr 1fr;
  gap: 1.5rem;
  margin-bottom: 2rem;
  
  @media (max-width: 768px) {
    grid-template-columns: 1fr;
  }
`;

const ChartCard = styled(motion.div)`
  background: white;
  border-radius: 16px;
  padding: 1.5rem;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
  border: 1px solid #e2e8f0;
`;

const ChartTitle = styled.h3`
  font-size: 1.125rem;
  font-weight: 600;
  color: #1e293b;
  margin-bottom: 1rem;
`;

const ChartContainer = styled.div`
  height: 300px;
  width: 100%;
`;

const WeatherSection = styled(motion.div)`
  background: white;
  border-radius: 16px;
  padding: 1.5rem;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
  border: 1px solid #e2e8f0;
  margin-bottom: 2rem;
`;

const WeatherGrid = styled.div`
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 1rem;
`;

const WeatherCard = styled.div`
  display: flex;
  align-items: center;
  gap: 1rem;
  padding: 1rem;
  background: #f8fafc;
  border-radius: 12px;
`;

const WeatherIcon = styled.div`
  width: 48px;
  height: 48px;
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: ${props => props.bgColor || '#e2e8f0'};
  color: ${props => props.color || '#64748b'};
  font-size: 1.5rem;
`;

const WeatherInfo = styled.div`
  flex: 1;
`;

const WeatherLabel = styled.div`
  font-size: 0.875rem;
  color: #64748b;
  margin-bottom: 0.25rem;
`;

const WeatherValue = styled.div`
  font-size: 1.25rem;
  font-weight: 600;
  color: #1e293b;
`;

const Analytics = () => {
  // Sample data for charts
  const yieldData = [
    { month: 'Jan', yield: 65, target: 70 },
    { month: 'Feb', yield: 68, target: 72 },
    { month: 'Mar', yield: 72, target: 75 },
    { month: 'Apr', yield: 75, target: 78 },
    { month: 'May', yield: 78, target: 80 },
    { month: 'Jun', yield: 82, target: 85 },
  ];

  const profitData = [
    { name: 'Wheat', value: 45, color: '#10b981' },
    { name: 'Rice', value: 30, color: '#3b82f6' },
    { name: 'Maize', value: 15, color: '#f59e0b' },
    { name: 'Others', value: 10, color: '#ef4444' },
  ];

  const soilHealthData = [
    { parameter: 'pH', value: 6.8, optimal: 7.0 },
    { parameter: 'N', value: 65, optimal: 70 },
    { parameter: 'P', value: 45, optimal: 50 },
    { parameter: 'K', value: 55, optimal: 60 },
  ];

  const weatherData = [
    { label: 'Temperature', value: '28°C', icon: '🌡️', bgColor: '#fef3c7', color: '#f59e0b' },
    { label: 'Humidity', value: '65%', icon: '💧', bgColor: '#dbeafe', color: '#3b82f6' },
    { label: 'Wind Speed', value: '12 km/h', icon: '💨', bgColor: '#e0e7ff', color: '#6366f1' },
    { label: 'Rainfall', value: '0.2mm', icon: '🌧️', bgColor: '#cffafe', color: '#06b6d4' },
    { label: 'UV Index', value: '7', icon: '☀️', bgColor: '#fef3c7', color: '#f59e0b' },
    { label: 'Pressure', value: '1013 hPa', icon: '📊', bgColor: '#f3e8ff', color: '#8b5cf6' }
  ];

  const stats = [
    {
      title: 'Total Yield',
      value: '2,450 kg',
      change: '+12%',
      positive: true,
      icon: TrendingUp,
      bgColor: '#dcfce7',
      color: '#10b981'
    },
    {
      title: 'Profit Margin',
      value: '₹45,600',
      change: '+8%',
      positive: true,
      icon: DollarSign,
      bgColor: '#dbeafe',
      color: '#3b82f6'
    },
    {
      title: 'Water Usage',
      value: '1,200 L',
      change: '-5%',
      positive: true,
      icon: Droplets,
      bgColor: '#cffafe',
      color: '#06b6d4'
    },
    {
      title: 'Efficiency',
      value: '87%',
      change: '+3%',
      positive: true,
      icon: BarChart3,
      bgColor: '#fef3c7',
      color: '#f59e0b'
    }
  ];

  return (
    <AnalyticsContainer
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.5 }}
    >
      <Header>
        <Title>Analytics Dashboard</Title>
        <Subtitle>
          Monitor your farm's performance and make data-driven decisions
        </Subtitle>
      </Header>

      <StatsGrid>
        {stats.map((stat, index) => (
          <StatCard
            key={stat.title}
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.5, delay: index * 0.1 }}
            whileHover={{ y: -4 }}
          >
            <StatHeader>
              <StatTitle>{stat.title}</StatTitle>
              <StatIcon bgColor={stat.bgColor} color={stat.color}>
                <stat.icon size={20} />
              </StatIcon>
            </StatHeader>
            <StatValue>{stat.value}</StatValue>
            <StatChange positive={stat.positive}>
              {stat.positive ? <TrendingUp size={14} /> : <TrendingDown size={14} />}
              {stat.change}
            </StatChange>
          </StatCard>
        ))}
      </StatsGrid>

      <ChartsGrid>
        <ChartCard
          initial={{ opacity: 0, x: -20 }}
          animate={{ opacity: 1, x: 0 }}
          transition={{ duration: 0.5, delay: 0.4 }}
        >
          <ChartTitle>Crop Yield Trend</ChartTitle>
          <ChartContainer>
            <ResponsiveContainer width="100%" height="100%">
              <LineChart data={yieldData}>
                <CartesianGrid strokeDasharray="3 3" stroke="#e2e8f0" />
                <XAxis dataKey="month" stroke="#64748b" />
                <YAxis stroke="#64748b" />
                <Tooltip 
                  contentStyle={{
                    backgroundColor: 'white',
                    border: '1px solid #e2e8f0',
                    borderRadius: '8px',
                    boxShadow: '0 4px 20px rgba(0, 0, 0, 0.1)'
                  }}
                />
                <Line 
                  type="monotone" 
                  dataKey="yield" 
                  stroke="#10b981" 
                  strokeWidth={3}
                  dot={{ fill: '#10b981', strokeWidth: 2, r: 4 }}
                />
                <Line 
                  type="monotone" 
                  dataKey="target" 
                  stroke="#3b82f6" 
                  strokeWidth={2}
                  strokeDasharray="5 5"
                  dot={{ fill: '#3b82f6', strokeWidth: 2, r: 4 }}
                />
              </LineChart>
            </ResponsiveContainer>
          </ChartContainer>
        </ChartCard>

        <ChartCard
          initial={{ opacity: 0, x: 20 }}
          animate={{ opacity: 1, x: 0 }}
          transition={{ duration: 0.5, delay: 0.6 }}
        >
          <ChartTitle>Profit Distribution</ChartTitle>
          <ChartContainer>
            <ResponsiveContainer width="100%" height="100%">
              <PieChart>
                <Pie
                  data={profitData}
                  cx="50%"
                  cy="50%"
                  innerRadius={60}
                  outerRadius={100}
                  paddingAngle={5}
                  dataKey="value"
                >
                  {profitData.map((entry, index) => (
                    <Cell key={`cell-${index}`} fill={entry.color} />
                  ))}
                </Pie>
                <Tooltip 
                  contentStyle={{
                    backgroundColor: 'white',
                    border: '1px solid #e2e8f0',
                    borderRadius: '8px',
                    boxShadow: '0 4px 20px rgba(0, 0, 0, 0.1)'
                  }}
                />
              </PieChart>
            </ResponsiveContainer>
          </ChartContainer>
        </ChartCard>
      </ChartsGrid>

      <ChartsGrid>
        <ChartCard
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.5, delay: 0.8 }}
        >
          <ChartTitle>Soil Health Parameters</ChartTitle>
          <ChartContainer>
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={soilHealthData}>
                <CartesianGrid strokeDasharray="3 3" stroke="#e2e8f0" />
                <XAxis dataKey="parameter" stroke="#64748b" />
                <YAxis stroke="#64748b" />
                <Tooltip 
                  contentStyle={{
                    backgroundColor: 'white',
                    border: '1px solid #e2e8f0',
                    borderRadius: '8px',
                    boxShadow: '0 4px 20px rgba(0, 0, 0, 0.1)'
                  }}
                />
                <Bar dataKey="value" fill="#10b981" radius={[4, 4, 0, 0]} />
                <Bar dataKey="optimal" fill="#3b82f6" radius={[4, 4, 0, 0]} />
              </BarChart>
            </ResponsiveContainer>
          </ChartContainer>
        </ChartCard>

        <ChartCard
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.5, delay: 1.0 }}
        >
          <ChartTitle>Weather Overview</ChartTitle>
          <WeatherGrid>
            {weatherData.map((weather, index) => (
              <WeatherCard key={weather.label}>
                <WeatherIcon bgColor={weather.bgColor} color={weather.color}>
                  {weather.icon}
                </WeatherIcon>
                <WeatherInfo>
                  <WeatherLabel>{weather.label}</WeatherLabel>
                  <WeatherValue>{weather.value}</WeatherValue>
                </WeatherInfo>
              </WeatherCard>
            ))}
          </WeatherGrid>
        </ChartCard>
      </ChartsGrid>
    </AnalyticsContainer>
  );
};

export default Analytics;
