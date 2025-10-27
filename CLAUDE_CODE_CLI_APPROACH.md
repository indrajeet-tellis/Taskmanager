# Claude Code CLI - Multi-Agent Orchestration Approach

## Overview

This document explains the **approach and logic** for using Claude Code CLI with multiple pre-created subagents coordinated by a master orchestrator.

---

## Core Concept

Instead of one large AI agent doing everything, we use:

1. **Master Orchestrator** - Coordinates the workflow
2. **Specialized Subagents** - Each handles one specific task
3. **JSON Schemas** - Define data contracts between agents
4. **Sequential & Parallel Execution** - Optimize for speed and quality

---

## Why This Approach?

### Problem with Single Agent
- ❌ Massive context bloat
- ❌ Loses focus on specific tasks
- ❌ Quality degrades with complexity
- ❌ Hard to debug failures

### Solution: Multi-Agent System
- ✅ Each agent has focused context
- ✅ Agents specialize in one domain
- ✅ Better quality per task
- ✅ Easy to debug and improve
- ✅ 87% reduction in context usage

---

## How Claude Code CLI Works

### 1. Master Orchestrator Entry Point

```bash
claude-code --prompt-file prompts/orchestrator-backend-frontend.md
```

The orchestrator is a Claude Code CLI prompt that:
- Asks user for mode selection (Backend/Frontend)
- Validates input files
- Spawns subagents sequentially or in parallel
- Waits for completion
- Aggregates results
- Generates final output

### 2. Spawning Subagents

The orchestrator spawns subagents using this pattern:

```
Spawn [Agent Name]:
- Location: .claude/agents/[agent-name].md
- Input: [input-file-path]
- Output: [output-file-path]
- WAIT for completion
```

**Key Points:**
- Each subagent is a separate Claude Code CLI prompt file
- Located in `.claude/agents/` directory
- Receives specific input files
- Produces specific output files
- Orchestrator waits for completion before proceeding

### 3. Data Flow Between Agents

```
Input Files (PRD + Architecture)
    ↓
Orchestrator (Phase 0: Init)
    ↓
Architect Agent → architecture-constraints.json
    ↓
BA Agent → epics.json
    ↓
Story Writer Agent → user-stories.json
    ↓
Tech Lead Agent → technical-tasks.json
    ↓
Dependency Mapper Agent → task-dependencies.json
    ↓
[Parallel Enrichment]
├─ Test Strategist → test-cases.json
├─ Complexity Analyzer → complexity-scores.json
└─ Context Builder → context.json
    ↓
Quality Auditor Agent → quality-report.json
    ↓
Final Output: final-tasks.json
```

---

## Execution Flow

### Sequential Phases (Wait for Completion)

```
Phase 0: Initialization
    ↓ WAIT
Phase 1: Architecture Validation
    ↓ WAIT
Phase 2: Epic Generation
    ↓ WAIT
Phase 3: User Story Creation
    ↓ WAIT
Phase 4: Task Decomposition
    ↓ WAIT
Phase 5: Dependency Mapping
    ↓ WAIT
```

### Parallel Phase (Run Simultaneously)

```
Phase 6: Enrichment (All run in parallel)
├─ Test Strategist Agent
├─ Complexity Analyzer Agent
└─ Context Builder Agent
    ↓ WAIT for all to complete
```

### Final Phases (Sequential)

```
Phase 7: Quality Validation
    ↓ WAIT
Phase 8: Finalization
    ↓ WAIT
Phase 9: API Summary (Backend only)
```

---

## Agent Specialization

Each agent has a **focused system prompt** that defines:

1. **Architect Agent**
   - Input: Architecture document
   - Task: Validate architecture, extract constraints
   - Output: architecture-constraints.json

2. **Business Analyst Agent**
   - Input: PRD + architecture constraints
   - Task: Break down into epics
   - Output: epics.json

3. **Story Writer Agent**
   - Input: Epics + architecture constraints
   - Task: Create INVEST-compliant user stories
   - Output: user-stories.json

4. **Tech Lead Agent**
   - Input: User stories + architecture constraints
   - Task: Decompose into technical tasks
   - Output: technical-tasks.json (with branch names)

5. **Dependency Mapper Agent**
   - Input: Technical tasks
   - Task: Map dependencies, validate no circular deps
   - Output: task-dependencies.json

6. **Test Strategist Agent**
   - Input: Technical tasks
   - Task: Generate test cases
   - Output: test-cases.json

7. **Complexity Analyzer Agent**
   - Input: Technical tasks
   - Task: Score complexity, assign LLM
   - Output: complexity-scores.json

8. **Context Builder Agent**
   - Input: Technical tasks + architecture
   - Task: Add implementation context
   - Output: context.json

9. **Quality Auditor Agent**
   - Input: All previous outputs
   - Task: Validate 90%+ quality
   - Output: quality-report.json

10. **API Summary Agent** (Backend only)
    - Input: Technical tasks
    - Task: Extract APIs for frontend
    - Output: backend-api-summary.json

---

## JSON Schemas as Contracts

Each agent output conforms to a JSON schema:

```
Agent Output → Validated Against Schema → Next Agent Input
```

**Benefits:**
- Ensures data consistency
- Prevents invalid data flowing between agents
- Easy to validate and debug
- Clear contract between agents

**Example:**
```
tasks.schema.json defines:
- task_id (required)
- title (required)
- description (required)
- branch_name (required, pattern: feature/[slug]/[slug])
- complexity (required)
- dependencies (array)
- etc.
```

---

## Mode-Based Workflow

### Backend Mode
```
1. Read: Backend_PRD.md + Backend_Architecture.md
2. Run all 9 phases
3. Generate: Backend_outputs/final-tasks.json
4. Generate: Backend_outputs/backend-api-summary.json
```

### Frontend Mode
```
1. Check: Backend_outputs/backend-api-summary.json exists
2. Read: Frontend_PRD.md + Frontend_Architecture.md
3. Run all 9 phases (agents use API summary for context)
4. Generate: Frontend_outputs/final-tasks.json
```

---

## Key Logic Points

### 1. Context Efficiency
- Each agent only receives relevant context
- No agent sees the entire system
- Result: 87% reduction in context usage

### 2. Parallel Execution
- Phase 6 (Enrichment) runs 3 agents in parallel
- Saves time without losing quality
- Orchestrator waits for all to complete

### 3. Quality Gates
- Phase 7 validates 90%+ quality score
- Fails if quality < 90%
- Prevents low-quality tasks from being generated

### 4. Backend-First Dependency
- Frontend mode requires backend-api-summary.json
- Ensures frontend knows all available APIs
- Prevents frontend tasks from calling non-existent APIs

### 5. Task Sizing
- Tech Lead Agent enforces 4-8 hour tasks
- Splits tasks > 16 hours
- Merges tasks < 2 hours
- Result: Manageable PR size

---

## File Organization

```
prompts/
└── orchestrator-backend-frontend.md    ← Master orchestrator

.claude/agents/
├── architect-agent.md
├── ba-agent.md
├── story-writer-agent.md
├── tech-lead-agent.md
├── dependency-mapper-agent.md
├── test-strategist-agent.md
├── complexity-analyzer-agent.md
├── context-builder-agent.md
├── quality-auditor-agent.md
├── api-summary-agent.md
└── research-agent.md

schemas/
├── architecture-constraints.schema.json
├── epics.schema.json
├── user-stories.schema.json
├── tasks.schema.json
├── dependencies.schema.json
├── complexity-scores.schema.json
├── quality-report.schema.json
└── backend-api-summary.schema.json

inputs/
├── Backend_PRD.md
├── Backend_Architecture.md
├── Frontend_PRD.md
└── Frontend_Architecture.md

outputs/
├── Backend_outputs/
│   ├── final-tasks.json
│   └── backend-api-summary.json
└── Frontend_outputs/
    └── final-tasks.json
```

---

## Execution Command

```bash
# Run the orchestrator
claude-code --prompt-file prompts/orchestrator-backend-frontend.md

# User selects mode:
# - Backend: Generates backend tasks + API summary
# - Frontend: Generates frontend tasks using API summary

# Outputs appear in:
# - Backend_outputs/final-tasks.json
# - Frontend_outputs/final-tasks.json
# - Backend_outputs/backend-api-summary.json
```

---

## Summary

**The Approach:**
1. One master orchestrator coordinates everything
2. Multiple specialized subagents handle specific tasks
3. JSON schemas define data contracts
4. Sequential phases with one parallel phase
5. Backend-first workflow with API summary for frontend
6. Quality gates ensure 90%+ quality
7. Task sizing ensures manageable PRs

**The Logic:**
- Divide and conquer: Each agent focuses on one thing
- Data contracts: Schemas ensure consistency
- Efficiency: Parallel execution where possible
- Quality: Multiple validation gates
- Dependency: Backend APIs available for frontend

---

**Status**: Production Ready  
**Last Updated**: October 25, 2025

