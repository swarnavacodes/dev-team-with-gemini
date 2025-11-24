# Architecture Diagram - Multi-Agent System

## System Architecture (Mermaid)

```mermaid
graph TB
    subgraph "Input"
        REQ[Requirements File<br/>markdown]
    end
    
    subgraph "Agent Layer"
        PO[Product Owner Agent<br/>Sarah]
        ARCH[Architect Agent<br/>David]
        SR[Senior Dev Agent<br/>Michael]
        DEV[Developer Agent<br/>Emily]
        QE[QE Agent<br/>Alex]
    end
    
    subgraph "LLM Layer"
        LLM[Google Gemini 2.0 Flash<br/>API]
    end
    
    subgraph "Utilities"
        FM[File Manager<br/>Parse & Save Code]
        PN[Project Namer<br/>Smart Naming]
        RP[Requirements Parser<br/>Extract Content]
        UI[UI Tester<br/>Test Plans]
    end
    
    subgraph "Output"
        DOCS[docs/<br/>User Stories, HLD, LLD,<br/>Tech Plan, Reviews]
        CODE[src/<br/>Generated Code Files]
        TESTS[tests/<br/>QE Reports, Test Plans,<br/>Test Scripts]
    end
    
    REQ --> RP
    RP --> PO
    
    PO --> LLM
    ARCH --> LLM
    SR --> LLM
    DEV --> LLM
    QE --> LLM
    
    LLM --> PO
    LLM --> ARCH
    LLM --> SR
    LLM --> DEV
    LLM --> QE
    
    PO --> FM
    ARCH --> FM
    SR --> FM
    DEV --> FM
    QE --> FM
    
    FM --> DOCS
    FM --> CODE
    FM --> TESTS
    
    PN -.-> FM
    UI -.-> QE
    
    style REQ fill:#e1f5ff
    style LLM fill:#fff4e1
    style DOCS fill:#e8f5e9
    style CODE fill:#e8f5e9
    style TESTS fill:#e8f5e9
    style PO fill:#bbdefb
    style ARCH fill:#bbdefb
    style SR fill:#bbdefb
    style DEV fill:#bbdefb
    style QE fill:#bbdefb
```

## Component Descriptions

### Agents
- **Product Owner (Sarah)**: Converts requirements into user stories
- **Architect (David)**: Creates HLD and LLD, performs code reviews
- **Senior Dev (Michael)**: Creates technical plans, reviews code
- **Developer (Emily)**: Generates production code
- **QE (Alex)**: Quality analysis, validation, test planning

### Utilities
- **File Manager**: Parses code blocks and saves files
- **Project Namer**: Generates smart project folder names
- **Requirements Parser**: Extracts project info from markdown
- **UI Tester**: Generates test plans and instructions

### LLM
- **Google Gemini 2.0 Flash**: Powers all agent reasoning
- **Free Tier**: 15 RPM, 1,500 requests/day
- **Cost**: $0 for this project

---

# Sequence Flow Diagram - Feedback Loop

## Complete Workflow with Feedback Loops (Mermaid)

```mermaid
sequenceDiagram
    participant User
    participant Main as Main Orchestrator
    participant PO as Product Owner
    participant Arch as Architect
    participant SR as Senior Dev
    participant Dev as Developer
    participant QE as QE Agent
    participant FS as File System
    
    User->>Main: requirements.md
    
    rect rgb(230, 240, 255)
        Note over Main,PO: Phase 1: User Stories
        Main->>PO: Generate user stories
        PO->>PO: Analyze requirements
        PO->>Main: User stories
        Main->>FS: Save user_stories.md
    end
    
    rect rgb(255, 240, 230)
        Note over Main,Arch: Phase 2: Architecture
        Main->>Arch: Create HLD
        Arch->>Arch: Design system
        Arch->>Main: HLD
        Main->>FS: Save hld.md
        
        Main->>Arch: Create LLD
        Arch->>Arch: Detail design
        Arch->>Main: LLD
        Main->>FS: Save lld.md
    end
    
    rect rgb(240, 255, 240)
        Note over Main,SR: Phase 3: Technical Plan
        Main->>SR: Create tech plan
        SR->>SR: Plan implementation
        SR->>Main: Technical plan
        Main->>FS: Save technical_plan.md
    end
    
    rect rgb(255, 250, 230)
        Note over Main,QE: Phase 4-6: Development Loop (Max 2 iterations)
        
        loop Iteration 1
            Main->>Dev: Generate code
            Dev->>Dev: Write code
            Dev->>Main: Code output
            Main->>FS: Save code files
            
            Main->>SR: Review code
            SR->>SR: Check config,<br/>dependencies,<br/>completeness
            SR->>Main: Review: REJECTED<br/>Missing Tailwind config
            Main->>FS: Save review_v1.md
            
            Note over Main,SR: Senior Dev found issues,<br/>skip QE, iterate
        end
        
        loop Iteration 2
            Main->>Dev: Fix code (with feedback)
            Dev->>Dev: Add Tailwind config,<br/>fix issues
            Dev->>Main: Updated code
            Main->>FS: Save code files
            
            Main->>SR: Review code
            SR->>SR: Validate fixes
            SR->>Main: Review: APPROVED
            Main->>FS: Save review_v2.md
            
            Note over Main,QE: Senior Dev approved,<br/>proceed to QE
            
            Main->>QE: Validate quality
            QE->>QE: Check files,<br/>analyze code
            QE->>Main: QE: APPROVED<br/>All files present
            Main->>FS: Save qe_report_v2.md
            
            Note over Main,QE: Both approved!<br/>Exit loop
        end
    end
    
    rect rgb(240, 255, 240)
        Note over Main,FS: Final Deliverables
        Main->>FS: Generate test artifacts
        Main->>User: ✅ Project Complete<br/>Status: Approved
    end
```

## Key Decision Points

### Senior Dev Review Decision
```mermaid
flowchart TD
    A[Developer generates code] --> B{Senior Dev Review}
    B -->|APPROVED| C[Proceed to QE]
    B -->|REJECTED| D[Send feedback to Developer]
    D --> E[Next Iteration]
    E --> A
    
    C --> F{QE Validation}
    F -->|APPROVED| G[✅ Final Approval]
    F -->|REJECTED| D
    
    style G fill:#90ee90
    style D fill:#ffcccb
```

### What Each Agent Checks
```mermaid
flowchart LR
    subgraph "Senior Dev Review"
        SR1[Configuration Files?]
        SR2[Tailwind Setup?]
        SR3[Dependencies Configured?]
        SR4[Follows Tech Plan?]
    end
    
    subgraph "QE Validation"
        QE1[All Files Present?]
        QE2[Code Quality?]
        QE3[Error Handling?]
        QE4[Test Coverage?]
    end
    
    SR1 & SR2 & SR3 & SR4 --> SROK{All Pass?}
    SROK -->|Yes| QE1
    SROK -->|No| REJECT[Reject & Feedback]
    
    QE1 & QE2 & QE3 & QE4 --> QEOK{All Pass?}
    QEOK -->|Yes| APPROVE[✅ Approve]
    QEOK -->|No| REJECT
    
    style APPROVE fill:#90ee90
    style REJECT fill:#ffcccb
```
