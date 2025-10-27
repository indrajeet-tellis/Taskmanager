# New Project Setup Checklist

Use this checklist when setting up a new project with the AI Task Generation System.

---

## Phase 1: Project Initialization

- [ ] Create project directory
- [ ] Initialize git repository
- [ ] Create main directories:
  - [ ] `prompts/`
  - [ ] `.claude/agents/`
  - [ ] `schemas/`
  - [ ] `inputs/`
  - [ ] `outputs/Backend_outputs/`
  - [ ] `outputs/Frontend_outputs/`

---

## Phase 2: Copy Reference Files

- [ ] Copy `SYSTEM_ARCHITECTURE_REFERENCE.md` to project root
- [ ] Copy `AGENT_CONTEXT_PROMPT.md` to project root
- [ ] Copy `NEW_PROJECT_SETUP_CHECKLIST.md` to project root

---

## Phase 3: Create Orchestrator

- [ ] Copy `prompts/orchestrator-backend-frontend.md` from reference project
- [ ] Update project-specific references if needed
- [ ] Verify orchestrator includes:
  - [ ] Mode selection (Backend/Frontend)
  - [ ] Input file validation
  - [ ] All 9 phases
  - [ ] Proper agent spawning syntax
  - [ ] Output directory handling

---

## Phase 4: Create Subagents

Create all agents in `.claude/agents/`:

- [ ] architect-agent.md
  - [ ] Validates architecture documents
  - [ ] Outputs architecture-constraints.json
  
- [ ] ba-agent.md
  - [ ] Generates epics from PRD
  - [ ] Outputs epics.json
  
- [ ] story-writer-agent.md
  - [ ] Creates INVEST-compliant user stories
  - [ ] Outputs user-stories.json
  
- [ ] tech-lead-agent.md
  - [ ] Decomposes stories into tasks
  - [ ] Includes branch_name field
  - [ ] Outputs technical-tasks.json
  
- [ ] dependency-mapper-agent.md
  - [ ] Maps task dependencies
  - [ ] Validates no circular dependencies
  - [ ] Outputs task-dependencies.json
  
- [ ] test-strategist-agent.md
  - [ ] Generates test cases
  - [ ] Outputs test-cases.json
  
- [ ] complexity-analyzer-agent.md
  - [ ] Scores task complexity
  - [ ] Assigns recommended LLM
  - [ ] Outputs complexity-scores.json
  
- [ ] context-builder-agent.md
  - [ ] Adds implementation context
  - [ ] Includes code examples
  - [ ] Outputs context.json
  
- [ ] quality-auditor-agent.md
  - [ ] Validates 90%+ quality score
  - [ ] Checks test coverage
  - [ ] Outputs quality-report.json
  
- [ ] api-summary-agent.md (Backend only)
  - [ ] Extracts APIs from backend tasks
  - [ ] Includes database models
  - [ ] Outputs backend-api-summary.json
  
- [ ] research-agent.md
  - [ ] Researches tech stack best practices
  - [ ] Outputs research-context.json

---

## Phase 5: Create JSON Schemas

Create all schemas in `/schemas/`:

- [ ] research-context.schema.json
- [ ] architecture-constraints.schema.json
- [ ] epics.schema.json
- [ ] user-stories.schema.json
- [ ] tasks.schema.json
  - [ ] Includes branch_name field
  - [ ] Pattern: `^feature/[a-z0-9-]+/[a-z0-9-]+$`
- [ ] dependencies.schema.json
- [ ] complexity-scores.schema.json
- [ ] quality-report.schema.json
- [ ] backend-api-summary.schema.json
  - [ ] Includes apis array
  - [ ] Includes database_models array
  - [ ] Includes authentication object
  - [ ] Includes external_services array
  - [ ] Includes environment_variables array
  - [ ] Includes error_codes array

---

## Phase 6: Create Input Templates

Create all templates in `/inputs/`:

- [ ] Backend_PRD.template.md
  - [ ] API Requirements section
  - [ ] Database Requirements section
  - [ ] Integration Requirements section
  - [ ] Non-Functional Requirements section
  - [ ] Technology Stack section

- [ ] Backend_Architecture.template.md
  - [ ] Technology Stack section
  - [ ] Database Design section
  - [ ] API Design section
  - [ ] Integration Points section
  - [ ] Non-Functional Requirements section
  - [ ] Deployment & Environment section

- [ ] Frontend_PRD.template.md
  - [ ] User Personas section
  - [ ] UI/UX Requirements section
  - [ ] Pages & Screens section
  - [ ] User Flows section
  - [ ] Backend API Integration section
  - [ ] Non-Functional Requirements section

- [ ] Frontend_Architecture.template.md
  - [ ] Technology Stack section
  - [ ] Project Structure section
  - [ ] Component Architecture section
  - [ ] State Management section
  - [ ] API Integration section
  - [ ] UI/UX Requirements section
  - [ ] Performance Optimization section
  - [ ] Security section
  - [ ] Testing Strategy section

---

## Phase 7: Verify Orchestrator Logic

- [ ] Phase 0: Initialization
  - [ ] Validates input files exist
  - [ ] Checks mode (Backend/Frontend)
  - [ ] Frontend mode checks for backend-api-summary.json

- [ ] Phase 1: Architecture Validation
  - [ ] Spawns architect-agent
  - [ ] Uses correct architecture file based on mode
  - [ ] Waits for completion

- [ ] Phase 2: Epic Generation
  - [ ] Spawns ba-agent
  - [ ] Passes PRD + architecture constraints
  - [ ] Waits for completion

- [ ] Phase 3: User Story Creation
  - [ ] Spawns story-writer-agent
  - [ ] Passes epics + architecture constraints
  - [ ] Waits for completion

- [ ] Phase 4: Task Decomposition
  - [ ] Spawns tech-lead-agent
  - [ ] Includes branch_name generation
  - [ ] Enforces task sizing (4-8 hours ideal)
  - [ ] Waits for completion

- [ ] Phase 5: Dependency Mapping
  - [ ] Spawns dependency-mapper-agent
  - [ ] Validates no circular dependencies
  - [ ] Waits for completion

- [ ] Phase 6: Enrichment (Parallel)
  - [ ] Spawns test-strategist-agent
  - [ ] Spawns complexity-analyzer-agent
  - [ ] Spawns context-builder-agent
  - [ ] Waits for all to complete

- [ ] Phase 7: Quality Validation
  - [ ] Spawns quality-auditor-agent
  - [ ] Validates 90%+ quality score
  - [ ] Fails if quality < 90%
  - [ ] Waits for completion

- [ ] Phase 8: Finalization
  - [ ] Generates final-tasks.json
  - [ ] Generates execution-plan.md
  - [ ] Outputs to correct directory

- [ ] Phase 9 (Backend Only): API Summary
  - [ ] Spawns api-summary-agent
  - [ ] Generates backend-api-summary.json
  - [ ] Only runs in Backend mode

---

## Phase 8: Test Orchestrator

- [ ] Create sample Backend_PRD.md
- [ ] Create sample Backend_Architecture.md
- [ ] Run orchestrator in Backend mode
- [ ] Verify Backend_outputs/ contains:
  - [ ] final-tasks.json
  - [ ] backend-api-summary.json
  - [ ] execution-plan.md

- [ ] Create sample Frontend_PRD.md
- [ ] Create sample Frontend_Architecture.md
- [ ] Run orchestrator in Frontend mode
- [ ] Verify Frontend_outputs/ contains:
  - [ ] final-tasks.json
  - [ ] execution-plan.md

---

## Phase 9: Validate Output Quality

- [ ] Check final-tasks.json structure
  - [ ] All required fields present
  - [ ] branch_name format correct
  - [ ] Task sizing 4-8 hours
  - [ ] No circular dependencies

- [ ] Check backend-api-summary.json (Backend only)
  - [ ] All APIs documented
  - [ ] Database models included
  - [ ] Authentication details present
  - [ ] External services listed
  - [ ] Environment variables documented

- [ ] Check execution-plan.md
  - [ ] Human-readable format
  - [ ] Correct execution order
  - [ ] Dependencies clear
  - [ ] Timeline estimates present

---

## Phase 10: Documentation

- [ ] Create README.md for project
- [ ] Document any project-specific customizations
- [ ] Create GETTING_STARTED.md for team
- [ ] Document how to run orchestrator
- [ ] Document output file locations
- [ ] Document how to use tasks with AI agents

---

## Phase 11: Ready for Use

- [ ] All files created and verified
- [ ] Orchestrator tested successfully
- [ ] Output quality validated
- [ ] Team trained on system
- [ ] Ready to generate tasks for new projects

---

## Quick Verification Commands

```bash
# Verify directory structure
ls -la prompts/
ls -la .claude/agents/
ls -la schemas/
ls -la inputs/
ls -la outputs/

# Verify orchestrator exists
cat prompts/orchestrator-backend-frontend.md | head -20

# Verify agents exist
ls -la .claude/agents/ | wc -l

# Verify schemas exist
ls -la schemas/ | wc -l

# Verify templates exist
ls -la inputs/*.template.md | wc -l

# Test orchestrator (Backend mode)
claude-code --prompt-file prompts/orchestrator-backend-frontend.md

# Verify outputs
ls -la Backend_outputs/
ls -la Frontend_outputs/
```

---

## Troubleshooting

### Issue: Orchestrator not finding agents
- [ ] Verify agents are in `.claude/agents/` directory
- [ ] Check agent file names match orchestrator references
- [ ] Verify orchestrator uses correct spawn syntax

### Issue: Schemas not validating
- [ ] Verify schema files are in `/schemas/` directory
- [ ] Check schema JSON syntax is valid
- [ ] Verify agent outputs match schema structure

### Issue: Backend API summary not generated
- [ ] Verify running in Backend mode first
- [ ] Check api-summary-agent.md exists
- [ ] Verify backend-api-summary.schema.json exists

### Issue: Frontend mode fails
- [ ] Verify Backend_outputs/backend-api-summary.json exists
- [ ] Check Frontend_PRD.md and Frontend_Architecture.md exist
- [ ] Verify orchestrator checks for backend summary

---

## Success Criteria

✅ All directories created  
✅ All files copied/created  
✅ Orchestrator runs without errors  
✅ Backend mode generates final-tasks.json  
✅ Backend mode generates backend-api-summary.json  
✅ Frontend mode generates final-tasks.json  
✅ All tasks have branch_name field  
✅ All tasks sized 4-8 hours (ideal)  
✅ Quality score >= 90%  
✅ No circular dependencies  
✅ Team trained and ready  

---

**Status**: Ready to use  
**Last Updated**: October 25, 2025

