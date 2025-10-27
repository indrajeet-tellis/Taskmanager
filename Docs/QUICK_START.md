# Quick Start Guide

## What You Need

### 1. **One Master Orchestrator File**
- `prompts/orchestrator.md` - This is the main file you run with Claude Code CLI

### 2. **Individual Agent Prompt Files** (Created beforehand)
All stored in `prompts/` directory:
- `research-agent.md`
- `architect-agent.md`
- `ba-agent.md`
- `story-writer-agent.md`
- `tech-lead-agent.md`
- `dependency-mapper-agent.md`
- `test-strategist-agent.md`
- `complexity-analyzer-agent.md`
- `context-builder-agent.md`
- `quality-auditor-agent.md`

### 3. **JSON Schemas** (Define data structure)
All stored in `schemas/` directory:
- `research-context.schema.json`
- `architecture-constraints.schema.json`
- `epics.schema.json`
- `user-stories.schema.json`
- `tasks.schema.json`
- `dependencies.schema.json`
- `complexity-scores.schema.json`
- `quality-report.schema.json`

### 4. **Your Input Documents**
- `inputs/PRD.md` - Your Product Requirements Document
- `inputs/Architecture.md` - Your Technical Architecture

---

## How It Works

### Simple Explanation:

1. **You create** your PRD and Architecture documents
2. **You run** one command: `claude-code --prompt-file prompts/orchestrator.md`
3. **Claude Code reads** the orchestrator.md file
4. **The orchestrator spawns** specialized subagents (using the prompt files you created)
5. **Each agent** reads its prompt file, does its job, outputs JSON
6. **Agents share data** via JSON files (validated against schemas)
7. **You get** production-ready tasks in `outputs/final-tasks.json`

---

## What are JSON Schemas?

**Think of schemas as contracts or blueprints.**

They define:
- What fields must exist
- What type each field is (string, number, array, etc.)
- What values are allowed
- Minimum/maximum lengths
- Required vs optional fields

**Example:**

If the schema says:
```json
{
  "task_id": {
    "type": "string",
    "pattern": "^TASK-[0-9]{3,}$"
  }
}
```

Then the agent MUST output:
```json
{
  "task_id": "TASK-001"  ✅ Valid
}
```

NOT:
```json
{
  "task_id": "task1"  ❌ Invalid (doesn't match pattern)
}
```

**Why schemas matter:**
- Ensures consistency across all agents
- Makes debugging easy
- Validates data automatically
- Prevents errors in downstream agents

---

## Step-by-Step Execution

### Step 1: Prepare Inputs

Create `inputs/PRD.md`:
```markdown
# Product Requirements Document

## Product Overview
[Describe your product]

## Goals
- Goal 1
- Goal 2

## User Personas
- Persona 1: Description
- Persona 2: Description

## Features
### Feature 1
Description...

### Feature 2
Description...

## Success Metrics
- Metric 1
- Metric 2

## Constraints
- Constraint 1
- Constraint 2
```

Create `inputs/Architecture.md`:
```markdown
# Technical Architecture

## Tech Stack
- Frontend: React 18 with TypeScript
- Backend: Node.js with Express
- Database: PostgreSQL
- Infrastructure: AWS (EC2, RDS, S3)

## Architectural Patterns
- MVC pattern for backend
- Component-based architecture for frontend
- RESTful API design

## Integration Points
- Stripe for payments
- SendGrid for emails
- AWS S3 for file storage

## Non-Functional Requirements
- Response time: < 200ms
- Uptime: 99.9%
- Support 10,000 concurrent users
```

### Step 2: Run the Orchestrator

```bash
claude-code --prompt-file prompts/orchestrator.md
```

### Step 3: Follow the Prompts

The orchestrator will:

**Phase 0:**
```
✅ PHASE 0 COMPLETE: Initialization
- Input files validated
- Research Agent spawned (running in background)
➡️ Proceeding to Phase 1...
```

**Phase 1:**
```
✅ PHASE 1 COMPLETE: Architecture Validation
Agent: Architect Agent
Output: outputs/architecture-constraints.json

Key Metrics:
- Validation Status: valid
- Tech Stack: React, Node.js, PostgreSQL
- Patterns Found: 3
- Issues: None

➡️ Ready to proceed to Phase 2? (yes/no)
```

Type: `yes`

**Continue through all phases...**

### Step 4: Review Final Output

Check `outputs/final-tasks.json`:
```json
{
  "tasks": [
    {
      "task_id": "TASK-001",
      "story_id": "US-001",
      "epic_id": "EP-001",
      "title": "Create user login API endpoint",
      "description": "Implement POST /api/auth/login endpoint...",
      "acceptance_criteria": [
        "Given valid credentials, when user logs in, then return JWT token",
        "Given invalid credentials, when user logs in, then return 401 error"
      ],
      "implementation_steps": [
        "Create auth.controller.js",
        "Implement login function",
        "Add JWT token generation",
        "Add error handling"
      ],
      "test_cases": [...],
      "complexity": "MEDIUM",
      "recommended_llm": "gpt-4o",
      "dependencies": []
    }
  ]
}
```

---

## What Each Agent Does

| Agent | Input | Output | Purpose |
|-------|-------|--------|---------|
| Research | Architecture.md | research-context.json | Gathers best practices for tech stack |
| Architect | Architecture.md | architecture-constraints.json | Validates architecture |
| BA | PRD.md + research + constraints | epics.json | Creates epics |
| Story Writer | epics.json + research | user-stories.json | Creates user stories |
| Tech Lead | stories + constraints + research | technical-tasks.json | Creates technical tasks |
| Dependency Mapper | technical-tasks.json | task-dependencies.json | Maps dependencies |
| Test Strategist | technical-tasks.json | test-cases.json | Adds test cases |
| Complexity Analyzer | technical-tasks.json | complexity-scores.json | Scores complexity |
| Context Builder | tasks + constraints + research | task-contexts.json | Adds context |
| Quality Auditor | enriched-tasks + constraints + PRD | quality-report.json | Validates quality |

---

## Data Flow

```
PRD.md + Architecture.md
         ↓
    [Research Agent] → research-context.json
         ↓
    [Architect Agent] → architecture-constraints.json
         ↓
    [BA Agent] → epics.json
         ↓
    [Story Writer] → user-stories.json
         ↓
    [Tech Lead] → technical-tasks.json
         ↓
    [Dependency Mapper] → task-dependencies.json
         ↓
    [Parallel: Test + Complexity + Context] → enriched-tasks.json
         ↓
    [Quality Auditor] → quality-report.json
         ↓
    final-tasks.json ✅
```

---

## Key Benefits

✅ **No coding required** - Just markdown prompts and JSON schemas
✅ **Claude Code handles orchestration** - Built-in subagent spawning
✅ **Parallel execution** - Phase 6 runs 3 agents simultaneously
✅ **Quality gates** - Won't proceed if critical issues found
✅ **Human-in-the-loop** - Confirm after each phase
✅ **AI-agent ready** - Tasks have all context needed for execution
✅ **Complexity-aware** - Routes tasks to appropriate LLMs

---

## Common Questions

**Q: Do I need to write code?**
A: No! Just create the markdown prompt files and JSON schemas. Claude Code does the rest.

**Q: Can I customize the agents?**
A: Yes! Edit the prompt files in `prompts/` to change agent behavior.

**Q: What if an agent fails?**
A: The orchestrator will retry once, then stop and report the error.

**Q: Can I skip phases?**
A: Not recommended. Each phase builds on the previous one.

**Q: How long does it take?**
A: Typically 7-10 minutes for a medium-sized project (20-50 tasks).

**Q: Can I run this multiple times?**
A: Yes! Just update your PRD/Architecture and re-run.

---

## Next Steps

1. ✅ Review the schemas in `schemas/` to understand data structure
2. ✅ Read the orchestrator prompt in `prompts/orchestrator.md`
3. ✅ Create your PRD and Architecture documents
4. ✅ Run: `claude-code --prompt-file prompts/orchestrator.md`
5. ✅ Review outputs and iterate

**You're ready to generate production-ready tasks!** 🚀

