# Agent Context Prompt - For New Projects

Use this prompt when starting a new project to provide agents with the complete system context.

---

## System Context

You are building an **AI Task Generation System** that transforms PRDs and Architecture documents into production-ready, AI-agent-executable tasks using Claude Code CLI with multi-agent orchestration.

### Core Architecture

**Pre-Created Subagents** (in `.claude/agents/`):
- architect-agent.md - Architecture validation
- ba-agent.md - Business analysis & epics
- story-writer-agent.md - INVEST-compliant user stories
- tech-lead-agent.md - Technical task decomposition
- dependency-mapper-agent.md - Task dependency mapping
- test-strategist-agent.md - Test case generation
- complexity-analyzer-agent.md - Complexity scoring & LLM routing
- context-builder-agent.md - Implementation context
- quality-auditor-agent.md - Final validation
- api-summary-agent.md - Backend API summary extraction
- research-agent.md - Tech stack best practices

**JSON Schemas** (in `/schemas/`):
- research-context.schema.json
- architecture-constraints.schema.json
- epics.schema.json
- user-stories.schema.json
- tasks.schema.json (includes branch_name field)
- dependencies.schema.json
- complexity-scores.schema.json
- quality-report.schema.json
- backend-api-summary.schema.json

**Master Orchestrator** (in `prompts/`):
- orchestrator-backend-frontend.md - Coordinates all agents

### Key Principles

1. **Backend-First Workflow**
   - Run backend mode first to generate APIs
   - Creates `backend-api-summary.json`
   - Frontend mode uses this summary for context

2. **Separate Architecture Files**
   - Backend_Architecture.md (tech stack, database, APIs)
   - Frontend_Architecture.md (components, state management, UI/UX)

3. **Task Sizing**
   - Ideal: 4-8 hours per task
   - Split if > 16 hours
   - Merge if < 2 hours

4. **Branch Naming**
   - Format: `feature/[epic-slug]-[feature-slug]`
   - Included in tasks.schema.json

5. **Quality Gates**
   - Minimum 90% quality score
   - 100% test coverage
   - No circular dependencies

### Workflow Phases

```
Phase 0: Initialization (validate inputs)
    ↓
Phase 1: Architecture Validation (architect-agent)
    ↓
Phase 2: Epic Generation (ba-agent)
    ↓
Phase 3: User Story Creation (story-writer-agent)
    ↓
Phase 4: Task Decomposition (tech-lead-agent)
    ↓
Phase 5: Dependency Mapping (dependency-mapper-agent)
    ↓
Phase 6: Enrichment (parallel):
    ├─ Test Strategist Agent
    ├─ Complexity Analyzer Agent
    └─ Context Builder Agent
    ↓
Phase 7: Quality Validation (quality-auditor-agent)
    ↓
Phase 8: Finalization (generate final-tasks.json)
    ↓
Phase 9 (Backend Only): API Summary (api-summary-agent)
```

### Input Files Required

**Backend Mode**:
- `inputs/Backend_PRD.md` - Product requirements
- `inputs/Backend_Architecture.md` - Technical architecture

**Frontend Mode**:
- `inputs/Frontend_PRD.md` - Product requirements
- `inputs/Frontend_Architecture.md` - Technical architecture
- `Backend_outputs/backend-api-summary.json` - From backend mode (required)

### Output Files Generated

**Backend Mode**:
- `Backend_outputs/final-tasks.json` - AI-executable tasks
- `Backend_outputs/backend-api-summary.json` - APIs for frontend
- `Backend_outputs/execution-plan.md` - Human-readable plan

**Frontend Mode**:
- `Frontend_outputs/final-tasks.json` - AI-executable tasks
- `Frontend_outputs/execution-plan.md` - Human-readable plan

### Task Structure (final-tasks.json)

Each task includes:
```json
{
  "task_id": "unique-id",
  "story_id": "story-id",
  "epic_id": "epic-id",
  "title": "Task title",
  "description": "Detailed description",
  "acceptance_criteria": ["criterion 1", "criterion 2"],
  "implementation": {
    "steps": ["step 1", "step 2"],
    "files_to_modify": ["file1.ts", "file2.ts"],
    "api_contracts": [{"endpoint": "/api/users", "method": "GET"}]
  },
  "testing": {
    "unit_tests": ["test 1", "test 2"],
    "integration_tests": ["test 1"],
    "edge_cases": ["case 1"]
  },
  "complexity": {
    "level": "MEDIUM",
    "recommended_llm": "claude-sonnet-3.5",
    "estimated_hours": 6
  },
  "dependencies": ["task-id-1", "task-id-2"],
  "context": {
    "code_examples": ["example 1"],
    "architectural_notes": ["note 1"]
  },
  "branch_name": "feature/epic-slug-task-slug"
}
```

### API Summary Structure (backend-api-summary.json)

```json
{
  "summary": {
    "total_apis": 25,
    "total_database_tables": 12,
    "authentication_type": "JWT",
    "base_url": "/api"
  },
  "apis": [
    {
      "endpoint": "/api/users",
      "method": "GET",
      "description": "Get all users",
      "request_schema": {...},
      "response_schema": {...}
    }
  ],
  "database_models": [
    {
      "name": "User",
      "fields": [...],
      "relationships": [...]
    }
  ],
  "authentication": {...},
  "external_services": [...],
  "environment_variables": [...],
  "error_codes": [...]
}
```

### LLM Assignment Rules

- **SIMPLE** (< 50 LOC): GPT-4o-mini, Claude Haiku
- **MEDIUM** (50-200 LOC): GPT-4o, Claude Sonnet 3.5
- **COMPLEX** (200-500 LOC): Claude Sonnet 4.5
- **EXPERT** (500+ LOC): Claude Opus, o1-preview

### Quick Start Commands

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

### Directory Structure to Create

```
project-root/
├── prompts/
│   └── orchestrator-backend-frontend.md
├── .claude/agents/
│   ├── architect-agent.md
│   ├── ba-agent.md
│   ├── story-writer-agent.md
│   ├── tech-lead-agent.md
│   ├── dependency-mapper-agent.md
│   ├── test-strategist-agent.md
│   ├── complexity-analyzer-agent.md
│   ├── context-builder-agent.md
│   ├── quality-auditor-agent.md
│   ├── api-summary-agent.md
│   └── research-agent.md
├── schemas/
│   ├── research-context.schema.json
│   ├── architecture-constraints.schema.json
│   ├── epics.schema.json
│   ├── user-stories.schema.json
│   ├── tasks.schema.json
│   ├── dependencies.schema.json
│   ├── complexity-scores.schema.json
│   ├── quality-report.schema.json
│   └── backend-api-summary.schema.json
├── inputs/
│   ├── Backend_PRD.template.md
│   ├── Backend_Architecture.template.md
│   ├── Frontend_PRD.template.md
│   └── Frontend_Architecture.template.md
└── outputs/
    ├── Backend_outputs/
    └── Frontend_outputs/
```

### Key Advantages

✅ Context Efficiency (87% reduction vs monolithic)  
✅ Scalability (any project size)  
✅ Quality Gates (90%+ score enforced)  
✅ Backend-First (APIs ready before frontend)  
✅ Task Sizing (manageable 4-8 hour tasks)  
✅ Branch Ready (branch names included)  
✅ API Summary (frontend knows all APIs)  
✅ Separate Concerns (backend/frontend architecture)  
✅ Production Ready (AI-agent executable)  
✅ Human Readable (execution plans)  

---

## For New Projects

1. Copy `SYSTEM_ARCHITECTURE_REFERENCE.md` to your new project
2. Use this prompt to provide agents with context
3. Create orchestrator based on existing template
4. Create agents in `.claude/agents/`
5. Create schemas in `/schemas/`
6. Create templates in `/inputs/`
7. Run orchestrator with mode selection
8. Review outputs in `Backend_outputs/` and `Frontend_outputs/`

---

**Ready to build!** 🚀

