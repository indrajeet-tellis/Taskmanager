# AI Task Generation System - Architecture Reference

## Overview

This document describes the complete system architecture for transforming PRDs and Architecture documents into production-ready, AI-agent-executable tasks using Claude Code CLI with multi-agent orchestration.

---

## Core Principles

1. **Pre-Created Subagents** - Agents defined in separate files (`.claude/agents/`) loaded on demand
2. **Schema-Driven** - All agent outputs conform to JSON schemas in `/schemas/`
3. **Context Efficiency** - Load only necessary agent prompts when needed (87% reduction achieved)
4. **Sequential Workflow** - 8-9 phases with parallel execution in enrichment phase
5. **Backend-First** - Create backend APIs before frontend tasks
6. **Separate Concerns** - Backend and Frontend have separate PRDs and Architecture files
7. **Task Sizing** - Optimal: 4-8 hours, split if > 16h, merge if < 2h
8. **Branch Management** - Format: `feature/[epic-slug]-[feature-slug]`

---

## Directory Structure

```
project-root/
├── prompts/
│   ├── orchestrator-backend-frontend.md    # Master coordinator (main entry point)
│   └── [other agent prompts if needed]
├── .claude/agents/
│   ├── architect-agent.md                  # Architecture validation
│   ├── ba-agent.md                         # Business analysis & epics
│   ├── story-writer-agent.md               # INVEST-compliant user stories
│   ├── tech-lead-agent.md                  # Technical task decomposition
│   ├── dependency-mapper-agent.md          # Task dependency mapping
│   ├── test-strategist-agent.md            # Test case generation
│   ├── complexity-analyzer-agent.md        # Complexity scoring & LLM routing
│   ├── context-builder-agent.md            # Implementation context
│   ├── quality-auditor-agent.md            # Final validation
│   ├── api-summary-agent.md                # Backend API summary extraction
│   └── research-agent.md                   # Tech stack best practices
├── schemas/
│   ├── research-context.schema.json
│   ├── architecture-constraints.schema.json
│   ├── epics.schema.json
│   ├── user-stories.schema.json
│   ├── tasks.schema.json
│   ├── dependencies.schema.json
│   ├── complexity-scores.schema.json
│   ├── quality-report.schema.json
│   └── backend-api-summary.schema.json     # NEW: For frontend context
├── inputs/
│   ├── Backend_PRD.template.md             # Backend PRD template
│   ├── Backend_Architecture.template.md    # Backend architecture template
│   ├── Frontend_PRD.template.md            # Frontend PRD template
│   ├── Frontend_Architecture.template.md   # Frontend architecture template
│   ├── Backend_PRD.md                      # Actual backend PRD (user creates)
│   ├── Backend_Architecture.md             # Actual backend architecture (user creates)
│   ├── Frontend_PRD.md                     # Actual frontend PRD (user creates)
│   └── Frontend_Architecture.md            # Actual frontend architecture (user creates)
└── outputs/
    ├── Backend_outputs/                    # Backend task outputs
    │   ├── final-tasks.json
    │   ├── backend-api-summary.json        # NEW: APIs for frontend
    │   └── [other intermediate files]
    └── Frontend_outputs/                   # Frontend task outputs
        ├── final-tasks.json
        └── [other intermediate files]
```

---

## Workflow Phases

### Phase 0: Initialization
- Validate input files exist
- Check for correct mode (Backend or Frontend)
- If Frontend mode: verify `Backend_outputs/backend-api-summary.json` exists

### Phase 1: Architecture Validation
- Spawn Architect Agent
- Input: `inputs/[Backend|Frontend]_Architecture.md`
- Output: `[Backend_outputs|Frontend_outputs]/architecture-constraints.json`

### Phase 2: Epic Generation
- Spawn Business Analyst Agent
- Input: PRD + Architecture constraints
- Output: `[Backend_outputs|Frontend_outputs]/epics.json`

### Phase 3: User Story Creation
- Spawn Story Writer Agent
- Input: Epics + Architecture constraints
- Output: `[Backend_outputs|Frontend_outputs]/user-stories.json`

### Phase 4: Task Decomposition
- Spawn Tech Lead Agent
- Input: User stories + Architecture constraints
- Output: `[Backend_outputs|Frontend_outputs]/technical-tasks.json`
- **NEW**: Includes `branch_name` field (format: `feature/[epic-slug]-[feature-slug]`)

### Phase 5: Dependency Mapping
- Spawn Dependency Mapper Agent
- Input: Technical tasks
- Output: `[Backend_outputs|Frontend_outputs]/task-dependencies.json`

### Phase 6: Enrichment (Parallel)
- **Test Strategist Agent**: Generate test cases
- **Complexity Analyzer Agent**: Score complexity & assign LLM
- **Context Builder Agent**: Add implementation context

### Phase 7: Quality Validation
- Spawn Quality Auditor Agent
- Validate 90%+ quality score
- Output: `[Backend_outputs|Frontend_outputs]/quality-report.json`

### Phase 8: Finalization
- Generate `final-tasks.json` (AI-agent ready)
- Generate `execution-plan.md` (human-readable)

### Phase 9 (Backend Only): API Summary
- Spawn API Summary Agent
- Extract APIs, database models, authentication, external services
- Output: `Backend_outputs/backend-api-summary.json`

---

## Key Features

### Backend-First Workflow
1. Run orchestrator in **Backend mode**
2. Generates backend tasks with APIs
3. Creates `backend-api-summary.json`
4. Then run orchestrator in **Frontend mode**
5. Frontend tasks reference backend APIs

### Separate Architecture Files
- **Backend_Architecture.md**: Tech stack, database, APIs, integrations
- **Frontend_Architecture.md**: Components, state management, UI/UX, performance

### Task Sizing Strategy
- **Ideal**: 4-8 hours per task
- **Split if**: > 16 hours
- **Merge if**: < 2 hours
- **Result**: Manageable PR size

### Branch Naming
- **Format**: `feature/[epic-slug]-[feature-slug]`
- **Example**: `feature/user-auth-registration`
- **Included in**: `tasks.schema.json` with pattern validation

### API Summary for Frontend
- **File**: `Backend_outputs/backend-api-summary.json`
- **Contains**: All APIs, database models, authentication, external services
- **Used by**: Frontend task generation for context

---

## Input Document Requirements

### Backend_PRD.md
- API Requirements
- Database Requirements
- Integration Requirements
- Non-Functional Requirements
- Technology Stack

### Backend_Architecture.md
- Tech stack (framework, database, cache, message queue)
- Database design & relationships
- API design & authentication
- Integration points
- Non-functional requirements (performance, scalability, security)
- Deployment & environment

### Frontend_PRD.md
- User Personas
- UI/UX Requirements
- Pages & Screens
- User Flows
- Backend API Integration
- Non-Functional Requirements

### Frontend_Architecture.md
- Tech stack (framework, styling, state management)
- Project structure
- Component architecture
- State management
- API integration
- UI/UX requirements
- Performance optimization
- Security
- Testing strategy

---

## Output Files

### final-tasks.json (Primary Output)
Each task includes:
- **Identifiers**: task_id, story_id, epic_id
- **Description**: title, description, acceptance criteria
- **Implementation**: step-by-step guide, files to modify, API contracts
- **Testing**: unit tests, integration tests, edge cases
- **Complexity**: level, recommended LLM, estimated hours
- **Dependencies**: prerequisite tasks
- **Context**: code examples, architectural notes
- **Branch Name**: `feature/[epic-slug]-[feature-slug]` ✨ NEW

### backend-api-summary.json (Backend Only)
- **summary**: total_apis, total_database_tables, authentication_type, base_url
- **apis**: endpoint, method, description, request_schema, response_schema
- **database_models**: name, fields, relationships
- **authentication**: method, token_expiration, refresh_strategy
- **external_services**: name, endpoints, authentication
- **environment_variables**: list of required env vars
- **error_codes**: standard error codes and meanings

### execution-plan.md (Human-Readable)
- Overview of all tasks
- Execution order
- Dependencies
- Estimated timeline

---

## Quality Gates

- **Minimum Quality Score**: 90%
- **Test Coverage**: 100% of tasks must have test cases
- **Dependency Validation**: No circular dependencies allowed
- **Architecture Alignment**: Tasks follow defined patterns

---

## LLM Assignment Rules

Tasks are classified and routed based on complexity:

- **SIMPLE** (< 50 LOC, basic CRUD): GPT-4o-mini, Claude Haiku
- **MEDIUM** (50-200 LOC, business logic): GPT-4o, Claude Sonnet 3.5
- **COMPLEX** (200-500 LOC, algorithms/security): Claude Sonnet 4.5
- **EXPERT** (500+ LOC, architecture): Claude Opus, o1-preview

---

## Quick Start

```bash
# 1. Create input files
cp inputs/Backend_PRD.template.md inputs/Backend_PRD.md
cp inputs/Backend_Architecture.template.md inputs/Backend_Architecture.md
cp inputs/Frontend_PRD.template.md inputs/Frontend_PRD.md
cp inputs/Frontend_Architecture.template.md inputs/Frontend_Architecture.md

# 2. Edit with your content
nano inputs/Backend_PRD.md
nano inputs/Backend_Architecture.md
nano inputs/Frontend_PRD.md
nano inputs/Frontend_Architecture.md

# 3. Run backend tasks
claude-code --prompt-file prompts/orchestrator-backend-frontend.md
# Select: Backend mode

# 4. Run frontend tasks
claude-code --prompt-file prompts/orchestrator-backend-frontend.md
# Select: Frontend mode

# 5. Review outputs
cat Backend_outputs/final-tasks.json
cat Frontend_outputs/final-tasks.json
cat Backend_outputs/backend-api-summary.json
```

---

## Key Advantages

✅ **Context Efficiency** - 87% reduction in context usage vs monolithic approach  
✅ **Scalability** - Works for any project size  
✅ **Quality Gates** - 90%+ quality score enforced  
✅ **Backend-First** - APIs ready before frontend development  
✅ **Task Sizing** - Manageable 4-8 hour tasks  
✅ **Branch Ready** - Branch names included in tasks  
✅ **API Summary** - Frontend knows all available APIs  
✅ **Separate Concerns** - Backend and frontend have own architecture  
✅ **Production Ready** - AI-agent executable tasks  
✅ **Human Readable** - Execution plans for team review  

---

## For New Projects

When starting a new project with this system:

1. **Copy this reference** to your new project
2. **Create orchestrator** based on `prompts/orchestrator-backend-frontend.md`
3. **Create agents** in `.claude/agents/` directory
4. **Create schemas** in `/schemas/` directory
5. **Create templates** in `/inputs/` directory
6. **Run orchestrator** with mode selection
7. **Review outputs** in `Backend_outputs/` and `Frontend_outputs/`

---

**Last Updated**: October 25, 2025  
**Version**: 1.0  
**Status**: Production Ready

