# IntentOS - Autonomous Goal Operating System 🤖

![IntentOS Banner](https://img.shields.io/badge/IntentOS-Autonomous%20AI-blue?style=for-the-badge&logo=robot)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat&logo=fastapi&logoColor=white)
![React](https://img.shields.io/badge/React-61DAFB?style=flat&logo=react&logoColor=black)
![MongoDB](https://img.shields.io/badge/MongoDB-47A248?style=flat&logo=mongodb&logoColor=white)
![OpenAI](https://img.shields.io/badge/OpenAI-412991?style=flat&logo=openai&logoColor=white)

> An intelligent, autonomous goal management system powered by AI agents that negotiate resources, resolve conflicts, and generate optimal action plans.

## 🌟 Overview

IntentOS is a revolutionary goal management platform that uses artificial intelligence to autonomously manage your goals. Unlike traditional todo apps, IntentOS employs multiple AI agents that work together to:

- **Negotiate Resources**: AI agents debate and allocate time/energy efficiently
- **Resolve Conflicts**: Automatically handle competing priorities and deadlines
- **Generate Action Plans**: Create optimized, executable plans based on your constraints
- **Learn & Adapt**: Improve recommendations based on your behavior patterns

## ✨ Key Features

### 🤖 AI-Powered Autonomy
- **Multi-Agent Negotiation**: AI agents debate resource allocation for optimal outcomes
- **Conflict Resolution**: Automatic handling of competing goals and priorities
- **Smart Scheduling**: Learns your optimal work times and energy patterns
- **Adaptive Learning**: System improves recommendations over time

### 🎨 Amazing User Interface
- **Animated Design**: Beautiful gradients, smooth animations, and floating particles
- **Professional UI**: Enterprise-grade design with micro-interactions
- **Responsive Layout**: Works perfectly on desktop, tablet, and mobile
- **Dark Mode Ready**: Foundation for dark theme implementation

### 📊 Advanced Analytics
- **Goal Tracking**: Visual progress bars and milestone celebrations
- **Performance Metrics**: Success rates, time allocation, and productivity trends
- **AI Insights**: Understand why AI made certain decisions
- **Custom Reports**: Export data for external analysis

### 🔗 Integration Ready
- **REST API**: Full API for third-party integrations
- **MongoDB**: Scalable document database for complex goal relationships
- **OpenAI Integration**: GPT-powered intelligent planning
- **Extensible Architecture**: Plugin system for future enhancements

## 🏗️ Architecture

```
IntentOS/
├── backend/                 # FastAPI Backend
│   ├── app.py              # Main FastAPI application
│   ├── models.py           # Pydantic data models
│   ├── agents.py           # AI agent implementations
│   ├── database.py         # MongoDB connection setup
│   └── requirements.txt    # Python dependencies
├── frontend/               # React Frontend
│   ├── src/
│   │   ├── App.js          # Main React component
│   │   ├── App.css         # Amazing animated styles
│   │   └── index.js        # React entry point
│   └── package.json        # Node dependencies
└── README.md              # This file
```

### Backend Components

- **FastAPI Application**: High-performance async web framework
- **AI Agents**: GoalAgent and GlobalPlanner classes for autonomous decision-making
- **MongoDB Collections**: Goals, Actions, and Outcomes storage
- **OpenAI Integration**: GPT models for intelligent planning and negotiation

### Frontend Components

- **React Dashboard**: Modern single-page application
- **Animated UI**: CSS custom properties with keyframe animations
- **Real-time Updates**: Live synchronization with backend
- **Responsive Design**: Mobile-first approach with adaptive layouts

## 🛠️ Tech Stack

### Backend
- **FastAPI**: Modern, fast web framework for building APIs
- **MongoDB**: NoSQL database for flexible goal storage
- **OpenAI API**: GPT integration for intelligent planning
- **Pydantic**: Data validation and serialization
- **Uvicorn**: ASGI server for high-performance deployment

### Frontend
- **React**: Component-based UI library
- **CSS3**: Advanced animations and modern styling
- **Fetch API**: Modern HTTP client for API communication
- **Responsive Design**: Mobile-first CSS Grid and Flexbox

### Development Tools
- **Python 3.8+**: Backend runtime
- **Node.js 16+**: Frontend build tools
- **Git**: Version control
- **VS Code**: Recommended IDE

## 📋 Prerequisites

Before running IntentOS, ensure you have:

- **Python 3.8 or higher**
- **Node.js 16 or higher**
- **MongoDB** (local installation or cloud service like MongoDB Atlas)
- **OpenAI API Key** (for AI functionality)

## 🚀 Installation

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/intentos.git
cd intentos
```

### 2. Git Commands Used for Project Setup
```bash
# Add backend files to staging
git add backend/

# Commit backend changes
git commit -m "Add complete backend and frontend code

- Backend: FastAPI app, AI agents, MongoDB integration, OpenAI API
- Frontend: React dashboard with animated UI, goal management interface
- All project files now included for complete IntentOS system"

# Add frontend files to staging (after resolving submodule issues)
git add frontend/

# Commit frontend changes
git commit -m "Complete IntentOS codebase

- Backend: Full FastAPI application with AI agents, MongoDB, OpenAI integration
- Frontend: Complete React dashboard with animated UI and goal management
- All source code, dependencies, and configuration files included
- Ready for deployment and demonstration"

# Push to GitHub
git push origin main
```

### 2. Backend Setup

#### Create Virtual Environment
```bash
cd backend
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

#### Install Dependencies
```bash
pip install -r requirements.txt
```

#### Environment Configuration
Create a `.env` file in the backend directory:
```env
MONGODB_URI=mongodb://localhost:27017/intentos
OPENAI_API_KEY=your_openai_api_key_here
```

#### Start MongoDB
Ensure MongoDB is running on your system:
```bash
# Using MongoDB service (Linux/macOS)
sudo systemctl start mongod

# Or using brew (macOS)
brew services start mongodb-community

# Or using Docker
docker run -d -p 27017:27017 --name mongodb mongo:latest
```

### 3. Frontend Setup
```bash
cd ../frontend
npm install
```

## 🎯 Usage

### Development Mode

#### Start Backend
```bash
cd backend
source venv/bin/activate  # or venv\Scripts\activate on Windows
uvicorn app:app --reload --host 0.0.0.0 --port 8000
```

#### Start Frontend
```bash
cd frontend
npm start
```

### Production Deployment

#### Backend
```bash
cd backend
uvicorn app:app --host 0.0.0.0 --port 8000
```

#### Frontend Build
```bash
cd frontend
npm run build
# Serve the build folder with any static server
```

## 📡 API Endpoints

### Goals Management
- `GET /goals` - Retrieve all goals
- `POST /goals` - Create a new goal
- `PUT /goals/{id}` - Update a goal
- `DELETE /goals/{id}` - Delete a goal

### Action Planning
- `POST /plan` - Generate AI-powered action plan
- `GET /actions` - Retrieve current actions
- `PUT /actions/{id}` - Mark action as completed

### Outcomes Tracking
- `GET /outcomes` - View goal outcomes and analytics
- `POST /outcomes` - Record goal completion results

### Example API Usage

```bash
# Create a goal
curl -X POST "http://localhost:8000/goals" \
     -H "Content-Type: application/json" \
     -d '{
       "name": "Complete Portfolio",
       "description": "Build a professional portfolio website",
       "priority": 9,
       "deadline": "2024-03-01",
       "resources_needed": {"time": 2, "energy": 7}
     }'

# Generate action plan
curl -X POST "http://localhost:8000/plan" \
     -H "Content-Type: application/json" \
     -d '{
       "available_time": 8,
       "energy_level": 7,
       "current_priorities": [],
       "deadlines": ["2024-03-01"]
     }'
```

## 🎮 Demo Scenarios

### Sample Goals for Testing
1. **Job Placement** (Priority: 9)
   - Complete portfolio website
   - Update resume and LinkedIn
   - Practice coding interviews

2. **Academic Excellence** (Priority: 8)
   - Study for final exams
   - Complete research paper
   - Attend study groups

3. **Fitness Goals** (Priority: 7)
   - Daily workout routine
   - Meal planning and prep
   - Track progress metrics

### Testing AI Negotiation
1. Add the sample goals above
2. Click "🚀 Generate Plan"
3. Watch AI agents negotiate resource allocation
4. Observe conflict resolution for competing priorities

## 🔧 Development

### Project Structure
```
intentos/
├── backend/
│   ├── app.py           # FastAPI routes and middleware
│   ├── models.py        # Data models and validation
│   ├── agents.py        # AI agent implementations
│   ├── database.py      # Database connection and operations
│   └── requirements.txt # Python dependencies
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── App.js       # Main React component
│   │   ├── App.css      # Styles and animations
│   │   └── index.js     # React entry point
│   └── package.json     # Node dependencies
└── README.md
```

### Adding New Features

#### Backend Features
1. Add new models in `models.py`
2. Implement agent logic in `agents.py`
3. Add API routes in `app.py`
4. Update database operations in `database.py`

#### Frontend Features
1. Add new components in `src/`
2. Update styles in `App.css`
3. Add API calls in `App.js`
4. Test responsive behavior

### Testing
```bash
# Backend tests
cd backend
python -m pytest

# Frontend tests
cd frontend
npm test
```

## 🤝 Contributing

We welcome contributions! Please follow these steps:

1. **Fork** the repository
2. **Create** a feature branch (`git checkout -b feature/amazing-feature`)
3. **Commit** your changes (`git commit -m 'Add amazing feature'`)
4. **Push** to the branch (`git push origin feature/amazing-feature`)
5. **Open** a Pull Request

### Development Guidelines
- Follow PEP 8 for Python code
- Use ESLint for JavaScript/React code
- Write descriptive commit messages
- Add tests for new features
- Update documentation

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **OpenAI** for GPT models powering intelligent planning
- **FastAPI** community for the amazing web framework
- **React** team for the powerful UI library
- **MongoDB** for flexible document storage

## 📞 Support

- **Issues**: [GitHub Issues](https://github.com/yourusername/intentos/issues)
- **Discussions**: [GitHub Discussions](https://github.com/yourusername/intentos/discussions)
- **Email**: support@intentos.ai

## 🚀 Future Roadmap

- [ ] Dark mode toggle
- [ ] Mobile app (React Native)
- [ ] Advanced analytics dashboard
- [ ] Third-party integrations
- [ ] Voice command support
- [ ] Multi-user collaboration
- [ ] Plugin ecosystem

---

**Built with ❤️ for autonomous goal achievement**

*Experience the future of goal management with IntentOS - where AI agents work autonomously to help you achieve your dreams!*
