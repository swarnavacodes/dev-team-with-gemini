# Project: Todo Application - Phase 1

## Overview
A modern web-based todo list application for managing daily tasks. This Phase 1 focuses on core functionality with a clean, professional interface. Users can create, view, update, and delete todo items with priority levels and tags, all persisted in a database.

## Functional Requirements

### Core Features
- Users can add new todo items with:
  - Required title (max 200 characters)
  - Optional description (max 1000 characters)
  - Priority level (Low, Medium, High)
  - Tags/categories (comma-separated)
  - Due date (optional)
- Users can mark items as complete/incomplete
- Users can edit existing todo items (all fields)
- Users can delete todo items
- Items persist across browser sessions using MongoDB
- Search functionality: Search by keyword in title or description
- Filter by:
  - Status (All, Active, Completed)
  - Priority (All, Low, Medium, High)
  - Tags
- Sort by:
  - Due date (ascending/descending)
  - Priority (high to low)
  - Creation date (newest/oldest)

### User Interface
- Clean, modern design using Tailwind CSS
- Responsive layout (mobile, tablet, desktop)
- Visual indicators:
  - Strikethrough for completed items
  - Color-coded priority badges (red=high, yellow=medium, green=low)
  - Overdue items highlighted
- Input validation with clear error messages
- Loading states for async operations
- Toast notifications for success/error feedback
- Empty state message when no todos exist

## Technical Requirements

### Technology Stack
- **Frontend:** React.js (v18+) with modern hooks
- **Backend:** Node.js with Express.js
- **Database:** MongoDB (Community Edition)
- **Styling:** Tailwind CSS
- **Date Handling:** Day.js (lightweight date library)
- **API Documentation:** Swagger/OpenAPI with swagger-ui-express and swagger-jsdoc
- **Infrastructure:** Docker Compose for easy local setup

### Architecture
- RESTful API design
- MVC pattern:
  - Models: Mongoose schemas
  - Views: React components
  - Controllers: Express route handlers
- Environment-based configuration (.env files)
- Clear separation of concerns

### API Endpoints
- `GET /api/todos` - Get all todos (with optional filters)
- `POST /api/todos` - Create new todo
- `GET /api/todos/:id` - Get single todo
- `PUT /api/todos/:id` - Update todo
- `DELETE /api/todos/:id` - Delete todo
- `PATCH /api/todos/:id/toggle` - Toggle completion status
- `GET /api-docs` - Interactive Swagger UI documentation

## Non-Functional Requirements

### Performance
- Page load time < 2 seconds
- API response time < 200ms
- Smooth UI transitions

### Security
- Input sanitization to prevent XSS
- MongoDB connection security
- Environment variables for sensitive data
- CORS configuration

### Usability
- Intuitive, user-friendly interface
- Clear error messages
- Helpful placeholder text
- Keyboard shortcuts (Enter to submit, Esc to cancel)

### Maintainability
- Clean, well-commented code
- Consistent naming conventions
- Modular component structure
- Reusable utility functions

## Deliverables
- Fully functional web application
- Source code with clear structure:
  - `/client` - React frontend
  - `/server` - Express backend
- Configuration files:
  - `docker-compose.yml` - MongoDB container setup
  - `.env.example` - Environment variables template
  - `package.json` - Dependencies for client and server
- API Documentation:
  - Swagger/OpenAPI specification with JSDoc comments in route files
  - Interactive Swagger UI accessible at `http://localhost:5000/api-docs`
  - Complete request/response schemas for all endpoints
  - Example requests and responses
- `README.md` with:
  - Prerequisites
  - Installation steps
  - How to run locally
  - Link to API documentation (Swagger UI)
  - Troubleshooting guide

## Out of Scope (Future Phases)
The following features are intentionally excluded from Phase 1 and can be added later:
- User authentication and multi-user support
- Real-time collaboration with WebSockets
- Subtasks and nested todos
- PWA/offline support
- Browser notifications
- Analytics dashboard
- Export/Import functionality
- Drag-and-drop reordering
- Dark mode
- TypeScript

## Success Criteria
Phase 1 is considered successful when:
- All CRUD operations work correctly
- Filtering and sorting function as expected
- UI is responsive and visually appealing
- Swagger documentation is complete and accessible
- Application runs via Docker with one command
- No critical bugs in core functionality
- Code is clean and maintainable