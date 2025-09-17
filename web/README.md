# VibeDev Web Interface

A comprehensive web interface for managing and testing projects with Branch Solver and vdev systems.

## 🏗️ Architecture Overview

### Technology Stack (Selected: FastAPI + React)
- **Backend**: FastAPI with SQLAlchemy ORM
- **Frontend**: React with TypeScript
- **Database**: SQLite (dev) / PostgreSQL (production)
- **Authentication**: JWT tokens with bcrypt
- **API Documentation**: Auto-generated OpenAPI/Swagger

### Project Structure
```
web/
├── backend/           # FastAPI backend
│   ├── app/
│   │   ├── api/       # API routes
│   │   ├── core/      # Configuration and security
│   │   ├── db/        # Database configuration
│   │   ├── models/    # SQLAlchemy models
│   │   ├── schemas/   # Pydantic schemas
│   │   ├── services/  # Business logic
│   │   └── utils/     # Utilities
│   └── requirements.txt
├── frontend/          # React frontend (planned)
│   ├── src/
│   ├── public/
│   └── package.json
└── docker-compose.yml # Development environment
```

## 🚀 Features Implemented

### ✅ Backend Foundation
- **FastAPI Application**: Main app with auto-documentation
- **Security System**: JWT authentication with bcrypt hashing
- **Database Models**: Project, BranchSession, Branch, Note models
- **Configuration Management**: Environment-based settings
- **CORS Support**: Ready for React frontend integration

### ✅ Authentication
- JWT token-based authentication
- Default admin user (change password in production!)
- Protected endpoints with dependency injection
- Login/logout endpoints

### 📋 Planned Features

#### Core Functionality
- [ ] **Project Management**
  - Add/remove projects
  - Auto-discover vdev configuration
  - Project health monitoring
  - File system integration

- [ ] **Branch Solver Integration**
  - Web-based branch creation and execution
  - Real-time execution monitoring
  - Visual comparison of results
  - Session management and history

- [ ] **Note System Management**
  - Web-based note creation using templates
  - Note browsing and editing
  - Search and organization
  - Export capabilities

- [ ] **User Interface**
  - Modern React dashboard
  - Real-time updates with WebSockets
  - Responsive design
  - Dark/light theme

#### Security Features
- [ ] User management system
- [ ] Role-based access control
- [ ] API rate limiting
- [ ] Audit logging
- [ ] Session management

## 🔧 Development Setup

### Backend Setup
```bash
cd web/backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
python -m app.main
```

### Default Credentials
- **Username**: `admin`
- **Password**: `changeme123`
- **⚠️ Change these in production!**

### API Documentation
Once running, visit:
- **Swagger UI**: http://localhost:8000/api/docs
- **ReDoc**: http://localhost:8000/api/redoc

## 🔐 Security Considerations

### Production Checklist
- [ ] Change default admin credentials
- [ ] Set secure SECRET_KEY environment variable
- [ ] Configure HTTPS/TLS
- [ ] Set up proper CORS origins
- [ ] Implement rate limiting
- [ ] Add request validation
- [ ] Set up monitoring and logging
- [ ] Database security (if using PostgreSQL)

### Environment Variables
```bash
SECRET_KEY=your-super-secret-key-here
DATABASE_URL=sqlite:///./vibedev.db
PROJECTS_ROOT=/path/to/your/projects
DEV_NOTES_ROOT=/path/to/your/dev-notes
ENVIRONMENT=production
```

## 🎯 API Endpoints

### Authentication
- `POST /api/auth/login` - User login
- `GET /api/auth/me` - Current user info
- `POST /api/auth/logout` - Logout

### Projects (Planned)
- `GET /api/projects/` - List projects
- `POST /api/projects/` - Create project
- `GET /api/projects/{id}` - Get project details
- `PUT /api/projects/{id}` - Update project
- `DELETE /api/projects/{id}` - Delete project

### Branch Solver (Planned) 
- `GET /api/branches/sessions` - List sessions
- `POST /api/branches/sessions` - Create session
- `GET /api/branches/sessions/{id}` - Get session details
- `POST /api/branches/sessions/{id}/execute` - Execute branches
- `GET /api/branches/sessions/{id}/compare` - Compare results

### Notes (Planned)
- `GET /api/notes/` - List notes
- `POST /api/notes/` - Create note
- `GET /api/notes/{id}` - Get note details
- `PUT /api/notes/{id}` - Update note
- `DELETE /api/notes/{id}` - Delete note

## 🧪 Testing Strategy

### Backend Testing
```bash
cd web/backend
pytest tests/
```

### Frontend Testing (Planned)
```bash
cd web/frontend
npm test
```

## 📈 Future Enhancements

### Phase 1 - Core Implementation
- Complete API endpoints
- React frontend development
- Basic project management

### Phase 2 - Advanced Features
- Real-time WebSocket updates
- Advanced Branch Solver visualizations
- Note system with rich editing
- User management system

### Phase 3 - Enterprise Features
- Multi-tenant support
- Advanced analytics
- Integration APIs
- Plugin system

## 🤝 Integration Points

### VDev System
- Direct integration with vdev CLI
- Template management
- Note synchronization

### Branch Solver
- Web-based execution
- Session persistence
- Result visualization

### File System
- Project auto-discovery
- File monitoring
- Backup systems

---

**Status**: Foundation complete, API implementation in progress
**Next**: Complete API endpoints and begin React frontend
**Timeline**: Core functionality targeted for next development session

## 🌐 Host Configuration Options

### Quick Start Commands

```bash
# Local development (localhost only)
make web-start-local    # 127.0.0.1:8000

# Remote access (allow external connections)
make web-start-remote   # 0.0.0.0:8000

# Development mode (non-standard port)
make web-start-dev      # 0.0.0.0:3001

# Testing mode
make web-start-test     # 127.0.0.1:9000
```

### Custom Configuration

```bash
# Using make parameters
make web-start WEB_HOST=192.168.1.100 WEB_PORT=8080

# Using environment variables  
WEB_HOST=0.0.0.0 WEB_PORT=5000 make web-start

# Check current configuration
make web-config
```

### Environment File

Create a `.env` file in `web/backend/` for persistent configuration:

```bash
cp web/backend/.env.example web/backend/.env
# Edit the .env file with your preferred settings
```

### Common Use Cases

| Scenario | Host | Port | Command |
|----------|------|------|---------|
| Local development | 127.0.0.1 | 8000 | `make web-start-local` |
| Team development | 0.0.0.0 | 8000 | `make web-start-remote` |
| Demo/testing | 0.0.0.0 | 3001 | `make web-start-dev` |  
| Integration tests | 127.0.0.1 | 9000 | `make web-start-test` |
| Specific network | 192.168.x.x | 8000 | `make web-start WEB_HOST=192.168.x.x` |

### Security Considerations

- **127.0.0.1**: Localhost only - most secure for development
- **0.0.0.0**: Allows all network interfaces - use with caution
- **Specific IP**: Binds to specific interface - good for controlled access
- **Production**: Always use HTTPS and proper firewall rules

### Dynamic CORS Configuration

The backend automatically configures CORS origins based on your host/port settings:
- Adds current host configuration to allowed origins
- Includes common development hosts
- Supports React development server on port 3000

