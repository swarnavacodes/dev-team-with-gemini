# Gemini Agents System - Enhanced Multi-Agent Workflow

A professional multi-agent software development system powered by Google Gemini AI. This system simulates a complete software development team with specialized roles working together to build applications from requirements.

## 🎯 Overview

The system uses specialized AI agents that work like a real development team:

1. **Product Owner (Sarah)** - Analyzes requirements and creates user stories
2. **Architect (David)** - Designs system architecture (HLD & LLD)
3. **Senior Developer (Michael)** - Creates detailed technical implementation plans
4. **Developer (Emily)** - Writes production-quality code
5. **Quality Engineer (Alex)** - Performs comprehensive quality analysis

## 📋 Prerequisites

- Python 3.9+
- Google Gemini API Key
- Docker Desktop (optional, for generated applications)

## 🚀 Installation

1. Clone or navigate to the project directory
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Create a `.env` file with your Gemini API key:
   ```env
   GOOGLE_API_KEY=your_api_key_here
   ```

## 💻 Usage

### Basic Usage

```bash
python main.py path/to/requirements.md
```

### Example

```bash
python main.py examples/todo_app_requirements.md
```

## 📝 Requirements File Format

Create a markdown file with your project requirements:

```markdown
# Project: Your Project Name

## Overview
Brief description of what you want to build

## Functional Requirements
- Feature 1
- Feature 2

## Technical Requirements
- Technology stack preferences
- Architecture constraints

## Non-Functional Requirements
- Performance requirements
- Security requirements
```

See `examples/todo_app_requirements.md` for a complete example.

## 📁 Output Structure

The system generates a complete project with organized deliverables:

```
project-name/
├── docs/
│   ├── user_stories.md      # Product Owner deliverable
│   ├── hld.md                # Architect deliverable (High-Level Design)
│   ├── lld.md                # Architect deliverable (Low-Level Design)
│   └── technical_plan.md    # Senior Dev deliverable
├── src/
│   ├── client/               # Frontend code
│   ├── server/               # Backend code
│   ├── docker-compose.yml    # Infrastructure
│   └── README.md             # Setup instructions
└── tests/
    └── qe_report.md          # QE deliverable with quality analysis
```

## 🔄 Workflow

1. **Requirements Analysis** → Product Owner creates user stories
2. **Architecture Design** → Architect creates HLD and LLD
3. **Technical Planning** → Senior Dev creates implementation plan
4. **Development** → Developer writes production code
5. **Quality Assurance** → QE performs comprehensive analysis

## 🎨 Features

- ✅ Requirements-driven development
- ✅ Professional documentation at each phase
- ✅ Production-quality code generation
- ✅ Comprehensive quality analysis
- ✅ Docker support for generated apps
- ✅ Smart project naming
- ✅ Organized project structure

## 🛠️ Configuration

Edit `config.py` to change:
- Gemini model selection
- Generation parameters (temperature, tokens, etc.)

## 📚 Examples

Check the `examples/` directory for sample requirements files:
- `todo_app_requirements.md` - Simple todo application

## 🤝 Contributing

The agent system can be extended by:
1. Adding new agents in `agents/`
2. Enhancing agent prompts for better output
3. Adding new utilities in `utils/`

## 📄 License

This project is for educational and development purposes.

## 🙏 Acknowledgments

Built with Google Gemini AI and inspired by professional software development practices.
