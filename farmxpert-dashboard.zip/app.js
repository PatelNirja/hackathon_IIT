// FarmXpert Dashboard JavaScript

// Application data
const farmData = {
    "farm_data": {
        "farm_name": "Green Valley Farm",
        "location": "Iowa, USA",
        "size_acres": 150,
        "weather": {
            "temperature": 72,
            "humidity": 65,
            "condition": "Partly Cloudy"
        }
    },
    "agents": {
        "crop_planning": [
            {"name": "Crop Selector", "status": "active", "icon": "🌱"},
            {"name": "Seed Selection", "status": "idle", "icon": "🌰"},
            {"name": "Soil Health", "status": "processing", "icon": "🌍"},
            {"name": "Fertilizer Advisor", "status": "idle", "icon": "💊"},
            {"name": "Irrigation Planner", "status": "active", "icon": "💧"},
            {"name": "Pest & Disease Diagnostic", "status": "idle", "icon": "🐛"},
            {"name": "Weather Watcher", "status": "active", "icon": "🌤️"},
            {"name": "Growth Stage Monitor", "status": "idle", "icon": "📈"}
        ],
        "farm_operations": [
            {"name": "Task Scheduler", "status": "active", "icon": "📅"},
            {"name": "Machinery & Equipment", "status": "idle", "icon": "🚜"},
            {"name": "Drone Command", "status": "processing", "icon": "🚁"},
            {"name": "Farm Layout & Mapping", "status": "idle", "icon": "🗺️"}
        ],
        "analytics": [
            {"name": "Yield Predictor", "status": "idle", "icon": "📊"},
            {"name": "Profit Optimization", "status": "idle", "icon": "💰"},
            {"name": "Carbon & Sustainability", "status": "idle", "icon": "🌿"}
        ],
        "supply_chain": [
            {"name": "Market Intelligence", "status": "active", "icon": "📈"},
            {"name": "Logistics & Storage", "status": "idle", "icon": "📦"},
            {"name": "Input Procurement", "status": "idle", "icon": "🛒"},
            {"name": "Crop Insurance & Risk", "status": "idle", "icon": "🛡️"}
        ],
        "farmer_support": [
            {"name": "Farmer Coach", "status": "idle", "icon": "👨‍🌾"},
            {"name": "Compliance & Certification", "status": "idle", "icon": "📜"},
            {"name": "Community Engagement", "status": "idle", "icon": "🤝"}
        ]
    },
    "active_communications": [
        {
            "agent": "Farm Orchestrator",
            "message": "Good morning! I've activated the weather monitoring and irrigation planning for today's conditions.",
            "timestamp": "09:15 AM"
        },
        {
            "agent": "Weather Watcher",
            "message": "Current conditions: 72°F, partly cloudy. Rain expected this afternoon (60% chance).",
            "timestamp": "09:12 AM"
        },
        {
            "agent": "Irrigation Planner",
            "message": "Adjusting irrigation schedule based on expected rainfall. Delaying morning watering for Field A.",
            "timestamp": "09:10 AM"
        }
    ],
    "soil_data": {
        "ph_level": 6.8,
        "nitrogen": "Medium",
        "phosphorus": "High",
        "potassium": "Medium",
        "moisture": 45
    },
    "tasks": [
        {
            "task": "Apply fertilizer to north field",
            "agent": "Fertilizer Advisor",
            "priority": "High",
            "due": "Today"
        },
        {
            "task": "Schedule drone survey for pest monitoring",
            "agent": "Drone Command",
            "priority": "Medium",
            "due": "Tomorrow"
        },
        {
            "task": "Review market prices for corn",
            "agent": "Market Intelligence",
            "priority": "Low",
            "due": "This week"
        }
    ]
};

// Application state
let selectedAgent = 'orchestrator';
let collapsedCategories = new Set();

// DOM Elements
let messagesContainer;
let tasksContainer;
let agentDetailsContainer;

// Initialize the application
document.addEventListener('DOMContentLoaded', function() {
    initializeDOM();
    populateAgents();
    displayMessages();
    displayTasks();
    updateStatusCounts();
    setupEventListeners();
    
    // Simulate real-time updates
    startRealTimeUpdates();
});

function initializeDOM() {
    messagesContainer = document.getElementById('messages');
    tasksContainer = document.getElementById('tasks');
    agentDetailsContainer = document.getElementById('agent-details');
}

function populateAgents() {
    const categories = document.querySelectorAll('.agent-category');
    
    categories.forEach(category => {
        const categoryType = category.dataset.category;
        const agentList = category.querySelector('.agent-list');
        const agents = farmData.agents[categoryType];
        
        if (agents) {
            agentList.innerHTML = '';
            agents.forEach(agent => {
                const agentElement = createAgentElement(agent, categoryType);
                agentList.appendChild(agentElement);
            });
        }
    });
}

function createAgentElement(agent, category) {
    const agentDiv = document.createElement('div');
    agentDiv.className = 'agent-item';
    agentDiv.dataset.agent = agent.name;
    agentDiv.dataset.category = category;
    
    agentDiv.innerHTML = `
        <span class="agent-icon">${agent.icon}</span>
        <span class="agent-name">${agent.name}</span>
        <span class="agent-status ${agent.status}"></span>
    `;
    
    agentDiv.addEventListener('click', () => selectAgent(agent, category));
    
    return agentDiv;
}

function selectAgent(agent, category) {
    // Remove previous selection
    document.querySelectorAll('.agent-item.active').forEach(item => {
        item.classList.remove('active');
    });
    
    document.querySelectorAll('.orchestrator-card.active').forEach(card => {
        card.classList.remove('active');
    });
    
    // Add selection to clicked agent
    const agentElement = document.querySelector(`[data-agent="${agent.name}"]`);
    if (agentElement) {
        agentElement.classList.add('active');
    }
    
    selectedAgent = agent.name;
    updateAgentDetails(agent, category);
}

function updateAgentDetails(agent, category) {
    const descriptions = {
        'orchestrator': 'The central coordinator managing all farm operations and agent communications.',
        'Crop Selector': 'Analyzes soil conditions and climate data to recommend optimal crop varieties for each field.',
        'Seed Selection': 'Provides recommendations on the best seed varieties based on soil analysis and market conditions.',
        'Soil Health': 'Monitors soil pH, nutrients, and moisture levels across all farm fields.',
        'Fertilizer Advisor': 'Calculates optimal fertilizer application rates based on soil tests and crop requirements.',
        'Irrigation Planner': 'Manages irrigation schedules based on weather forecasts and soil moisture data.',
        'Pest & Disease Diagnostic': 'Identifies potential pest and disease threats using image recognition and field sensors.',
        'Weather Watcher': 'Provides real-time weather monitoring and forecasts for precision farming decisions.',
        'Growth Stage Monitor': 'Tracks crop development stages and provides growth optimization recommendations.',
        'Task Scheduler': 'Coordinates daily farm operations and schedules tasks across all farm activities.',
        'Machinery & Equipment': 'Manages farm equipment maintenance schedules and operational efficiency.',
        'Drone Command': 'Controls autonomous drone surveys for crop monitoring and data collection.',
        'Farm Layout & Mapping': 'Maintains digital field maps and optimizes farm layout for efficiency.',
        'Yield Predictor': 'Forecasts expected crop yields based on current conditions and historical data.',
        'Profit Optimization': 'Analyzes costs and revenues to maximize farm profitability.',
        'Carbon & Sustainability': 'Tracks carbon footprint and suggests sustainable farming practices.',
        'Market Intelligence': 'Monitors commodity prices and market trends for optimal selling decisions.',
        'Logistics & Storage': 'Manages grain storage and transportation logistics.',
        'Input Procurement': 'Sources and purchases seeds, fertilizers, and other farm inputs at optimal prices.',
        'Crop Insurance & Risk': 'Manages crop insurance policies and assesses farm operational risks.',
        'Farmer Coach': 'Provides personalized farming advice and best practice recommendations.',
        'Compliance & Certification': 'Ensures compliance with agricultural regulations and certification requirements.',
        'Community Engagement': 'Connects with other farmers and agricultural communities for knowledge sharing.'
    };
    
    const description = descriptions[agent.name] || descriptions['orchestrator'];
    
    agentDetailsContainer.innerHTML = `
        <h3>${agent.name || 'Farm Orchestrator'}</h3>
        <p>${description}</p>
        <div class="agent-actions">
            <button class="btn btn--primary" onclick="sendCommand('${agent.name}')">Send Command</button>
            <button class="btn btn--outline" onclick="viewLogs('${agent.name}')">View Logs</button>
        </div>
    `;
}

function displayMessages() {
    messagesContainer.innerHTML = '';
    
    farmData.active_communications.forEach(comm => {
        const messageDiv = document.createElement('div');
        messageDiv.className = 'message';
        
        messageDiv.innerHTML = `
            <div class="message-header">
                <span class="message-agent">${comm.agent}</span>
                <span class="message-time">${comm.timestamp}</span>
            </div>
            <div class="message-content">${comm.message}</div>
        `;
        
        messagesContainer.appendChild(messageDiv);
    });
}

function displayTasks() {
    tasksContainer.innerHTML = '';
    
    farmData.tasks.forEach(task => {
        const taskDiv = document.createElement('div');
        taskDiv.className = 'task-item';
        
        const priorityClass = task.priority.toLowerCase();
        
        taskDiv.innerHTML = `
            <span class="task-priority ${priorityClass}"></span>
            <div class="task-content">
                <div>${task.task}</div>
                <div class="task-agent">${task.agent} • ${task.due}</div>
            </div>
        `;
        
        tasksContainer.appendChild(taskDiv);
    });
}

function updateStatusCounts() {
    let activeCount = 0;
    let processingCount = 0;
    let idleCount = 0;
    
    // Count orchestrator as active
    activeCount++;
    
    // Count agents by status
    Object.values(farmData.agents).forEach(category => {
        category.forEach(agent => {
            switch(agent.status) {
                case 'active':
                    activeCount++;
                    break;
                case 'processing':
                    processingCount++;
                    break;
                case 'idle':
                    idleCount++;
                    break;
            }
        });
    });
    
    document.getElementById('active-count').textContent = activeCount;
    document.getElementById('processing-count').textContent = processingCount;
    document.getElementById('idle-count').textContent = idleCount;
}

function setupEventListeners() {
    // Category toggle functionality
    document.querySelectorAll('.category-header').forEach(header => {
        header.addEventListener('click', toggleCategory);
    });
    
    // Orchestrator selection
    document.querySelector('.orchestrator-card').addEventListener('click', selectOrchestrator);
}

function toggleCategory(event) {
    const category = event.currentTarget.closest('.agent-category');
    const categoryType = category.dataset.category;
    const toggle = category.querySelector('.category-toggle');
    const agentList = category.querySelector('.agent-list');
    
    if (collapsedCategories.has(categoryType)) {
        // Expand category
        collapsedCategories.delete(categoryType);
        category.classList.remove('collapsed');
        agentList.style.display = 'block';
        toggle.style.transform = 'rotate(0deg)';
    } else {
        // Collapse category
        collapsedCategories.add(categoryType);
        category.classList.add('collapsed');
        agentList.style.display = 'none';
        toggle.style.transform = 'rotate(-90deg)';
    }
}

function selectOrchestrator() {
    // Remove previous selections
    document.querySelectorAll('.agent-item.active').forEach(item => {
        item.classList.remove('active');
    });
    
    // Activate orchestrator
    document.querySelector('.orchestrator-card').classList.add('active');
    selectedAgent = 'orchestrator';
    
    updateAgentDetails({ name: 'Farm Orchestrator' }, 'orchestrator');
}

function sendCommand(agentName) {
    // Simulate sending a command
    const commands = [
        `Initiating diagnostic scan...`,
        `Updating parameters for ${agentName}...`,
        `Command sent successfully to ${agentName}`,
        `Processing request...`
    ];
    
    const randomCommand = commands[Math.floor(Math.random() * commands.length)];
    addMessage(agentName, randomCommand);
}

function viewLogs(agentName) {
    // Simulate viewing logs
    const logMessages = [
        `Last activity: Data collection completed at 08:45 AM`,
        `Status: All systems operational`,
        `Recent actions: Updated field parameters`,
        `Performance: Optimal efficiency maintained`
    ];
    
    const randomLog = logMessages[Math.floor(Math.random() * logMessages.length)];
    addMessage(agentName, `Log: ${randomLog}`);
}

function addMessage(agent, message) {
    const now = new Date();
    const timestamp = now.toLocaleTimeString([], {hour: '2-digit', minute:'2-digit'});
    
    const messageDiv = document.createElement('div');
    messageDiv.className = 'message';
    messageDiv.innerHTML = `
        <div class="message-header">
            <span class="message-agent">${agent}</span>
            <span class="message-time">${timestamp}</span>
        </div>
        <div class="message-content">${message}</div>
    `;
    
    messagesContainer.insertBefore(messageDiv, messagesContainer.firstChild);
    
    // Limit to 10 messages
    const messages = messagesContainer.querySelectorAll('.message');
    if (messages.length > 10) {
        messagesContainer.removeChild(messages[messages.length - 1]);
    }
}

function startRealTimeUpdates() {
    // Simulate real-time agent status updates
    setInterval(() => {
        const agents = document.querySelectorAll('.agent-item');
        const randomAgent = agents[Math.floor(Math.random() * agents.length)];
        
        if (randomAgent) {
            const statusElement = randomAgent.querySelector('.agent-status');
            const currentStatus = statusElement.className.split(' ').pop();
            
            // Occasionally change agent status
            if (Math.random() < 0.1) { // 10% chance every 5 seconds
                const statuses = ['active', 'idle', 'processing'];
                const newStatus = statuses[Math.floor(Math.random() * statuses.length)];
                
                statusElement.className = `agent-status ${newStatus}`;
                
                // Update counts
                updateStatusCounts();
                
                // Add a status message
                const agentName = randomAgent.dataset.agent;
                const statusMessages = {
                    'active': `${agentName} is now active and monitoring conditions`,
                    'idle': `${agentName} has completed current tasks and is on standby`,
                    'processing': `${agentName} is processing data and updating recommendations`
                };
                
                addMessage(agentName, statusMessages[newStatus]);
            }
        }
    }, 5000); // Update every 5 seconds
    
    // Simulate periodic weather updates
    setInterval(() => {
        const temps = [70, 71, 72, 73, 74];
        const conditions = ['Clear', 'Partly Cloudy', 'Cloudy', 'Light Rain'];
        
        const newTemp = temps[Math.floor(Math.random() * temps.length)];
        const newCondition = conditions[Math.floor(Math.random() * conditions.length)];
        
        document.querySelector('.temperature').textContent = `${newTemp}°F`;
        document.querySelector('.condition').textContent = newCondition;
        
        // Update weather watcher message
        if (Math.random() < 0.3) { // 30% chance every 10 seconds
            addMessage('Weather Watcher', `Weather update: ${newTemp}°F, ${newCondition.toLowerCase()}`);
        }
    }, 10000); // Update every 10 seconds
}

// Initialize the orchestrator as selected by default
setTimeout(() => {
    selectOrchestrator();
}, 100);