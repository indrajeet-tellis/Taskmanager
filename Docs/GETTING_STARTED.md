# Getting Started - Quick Reference

## ✅ Pre-Flight Checklist

Before running the system, verify you have:

- [ ] Claude Code CLI installed
- [ ] All 10 agent prompt files in `prompts/` directory
- [ ] All 8 JSON schema files in `schemas/` directory
- [ ] All documentation files (README.md, QUICK_START.md, etc.)
- [ ] Template files (PRD.template.md, Architecture.template.md)
- [ ] `outputs/` directory created (or will be created automatically)

---

## 🚀 Quick Start (5 Minutes)

### Step 1: Prepare Your Documents (2 min)

```bash
# Copy templates
cp inputs/PRD.template.md inputs/PRD.md
cp inputs/Architecture.template.md inputs/Architecture.md

# Edit with your content
nano inputs/PRD.md          # Fill in your product requirements
nano inputs/Architecture.md # Fill in your technical architecture
```

### Step 2: Run the Orchestrator (1 min)

```bash
claude-code --prompt-file prompts/orchestrator.md
```

### Step 3: Follow the Prompts (2 min)

The system will guide you through 8 phases:
1. **Phase 0**: Initialization
2. **Phase 1**: Architecture Validation
3. **Phase 2**: Epic Generation
4. **Phase 3**: User Story Creation
5. **Phase 4**: Task Decomposition
6. **Phase 5**: Dependency Mapping
7. **Phase 6**: Enrichment (parallel)
8. **Phase 7**: Quality Validation
9. **Phase 8**: Finalization

At each phase, review the output and confirm to proceed.

### Step 4: Get Your Results (Immediate)

```bash
# View final tasks
cat outputs/final-tasks.json

# View execution plan
cat outputs/execution-plan.md

# View quality report
cat outputs/quality-report.json
```

---

## 📋 What to Put in PRD.md

### Minimum Required Sections:

1. **Product Overview**
   - What is your product?
   - What problem does it solve?

2. **Goals**
   - What are you trying to achieve?
   - How will you measure success?

3. **User Personas**
   - Who will use this product?
   - What are their needs?

4. **Features**
   - What are the main features?
   - What does each feature do?

5. **Requirements**
   - Functional requirements
   - Non-functional requirements

### Example PRD Structure:

```markdown
# Product Requirements Document

## Product Overview
A task management app for remote teams

## Goals
- Increase team productivity by 30%
- Reduce task tracking time by 50%

## User Personas
- Project Manager: Needs to track team progress
- Developer: Needs to see assigned tasks

## Features
### Feature 1: Task Creation
Users can create tasks with title, description, and due date

### Feature 2: Task Assignment
Users can assign tasks to team members

## Requirements
- Users must be able to create tasks
- Users must be able to assign tasks
- System must support 1000 concurrent users
```

---

## 📋 What to Put in Architecture.md

### Minimum Required Sections:

1. **Tech Stack**
   - Frontend framework and language
   - Backend framework and language
   - Database
   - Infrastructure/hosting

2. **Architectural Patterns**
   - What patterns are you using?
   - Why did you choose them?

3. **Integration Points**
   - What external services do you use?
   - How do you integrate with them?

4. **Non-Functional Requirements**
   - Performance targets
   - Scalability requirements
   - Security requirements
   - Reliability requirements

### Example Architecture Structure:

```markdown
# Technical Architecture

## Tech Stack
- Frontend: React 18 with TypeScript
- Backend: Node.js with Express
- Database: PostgreSQL
- Infrastructure: AWS

## Architectural Patterns
- MVC pattern for backend
- Component-based architecture for frontend

## Integration Points
- Stripe for payments
- SendGrid for emails
- AWS S3 for file storage

## Non-Functional Requirements
- Response time: < 200ms
- Uptime: 99.9%
- Support 1000 concurrent users
```

---

## 🎯 Expected Output

### final-tasks.json

Contains all tasks ready for AI coding agents:

```json
{
  "tasks": [
    {
      "task_id": "TASK-001",
      "story_id": "US-001",
      "epic_id": "EP-001",
      "title": "Create User model",
      "description": "...",
      "acceptance_criteria": [...],
      "implementation_steps": [...],
      "files_to_modify": [...],
      "test_cases": {...},
      "complexity": "MEDIUM",
      "recommended_llm": "gpt-4o",
      "estimated_hours": 4,
      "dependencies": [],
      "context": {...}
    }
  ]
}
```

### execution-plan.md

Human-readable summary:

```markdown
# Execution Plan

## Summary
- Total Tasks: 15
- Total Estimated Hours: 60
- Estimated Calendar Days: 8
- Critical Path: 40 hours

## Phase 1: Foundation (Days 1-2)
- TASK-001: Create User model
- TASK-002: Create database schema

## Phase 2: API (Days 3-4)
- TASK-003: Implement registration endpoint
- TASK-004: Implement login endpoint

...
```

### quality-report.json

Quality metrics and validation:

```json
{
  "overall_quality_score": 92,
  "is_production_ready": true,
  "completeness_score": 95,
  "architecture_alignment_score": 90,
  "test_coverage_score": 88,
  "ai_readiness_score": 94,
  "issues": [...],
  "recommendations": [...]
}
```

---

## 🔧 Troubleshooting

### Issue: "File not found" error

**Solution**: Make sure all files are in the correct directories:
```bash
# Check prompts directory
ls -la prompts/

# Check schemas directory
ls -la schemas/

# Check inputs directory
ls -la inputs/
```

### Issue: "Schema validation failed"

**Solution**: Check that your PRD.md and Architecture.md are valid markdown:
```bash
# Verify files exist and have content
cat inputs/PRD.md
cat inputs/Architecture.md
```

### Issue: "Quality score < 90%"

**Solution**: Review the quality report and fix issues:
```bash
# Check quality report
cat outputs/quality-report.json

# Fix issues and re-run
claude-code --prompt-file prompts/orchestrator.md
```

### Issue: "Circular dependencies detected"

**Solution**: Review task dependencies and break circular chains:
```bash
# Check dependency mapping
cat outputs/task-dependencies.json

# Identify circular chains and fix in PRD/Architecture
```

---

## 📚 Documentation Guide

| Document | Purpose | Read When |
|----------|---------|-----------|
| **README.md** | Complete system documentation | First - understand the system |
| **QUICK_START.md** | Step-by-step usage guide | Before running the system |
| **SYSTEM_SUMMARY.md** | Architecture overview | Want to understand design |
| **COMPLETION_SUMMARY.md** | What was created | Want to see what you have |
| **FILE_STRUCTURE.md** | Directory structure | Need to find a file |
| **GETTING_STARTED.md** | This file | Quick reference |

---

## 💡 Pro Tips

### Tip 1: Start Small
Test with a small PRD (2-3 features) before running on large projects.

### Tip 2: Review Each Phase
Don't skip phase confirmations. Review output and fix issues before proceeding.

### Tip 3: Check Quality Report
Always review the quality report. Address issues before implementation.

### Tip 4: Use Templates
The templates are comprehensive. Fill them out completely for best results.

### Tip 5: Iterate
If quality score < 90%, fix issues and re-run. The system improves with iteration.

---

## 🎯 Next Steps

1. **Read README.md** (5 min)
   - Understand the system architecture
   - Learn about each agent

2. **Prepare Your Documents** (15 min)
   - Copy templates to PRD.md and Architecture.md
   - Fill in your content

3. **Run the System** (10 min)
   - Execute: `claude-code --prompt-file prompts/orchestrator.md`
   - Follow the prompts

4. **Review Outputs** (10 min)
   - Check final-tasks.json
   - Check quality-report.json
   - Check execution-plan.md

5. **Start Implementation** (Ongoing)
   - Use final-tasks.json with AI coding agents
   - Each task has all context needed

---

## ✨ Key Features

✅ **No Custom Code** - Just markdown and JSON  
✅ **Claude Code Native** - Uses built-in subagent spawning  
✅ **Production-Ready** - Every task is complete and testable  
✅ **Quality Assured** - 90% quality threshold  
✅ **AI-Agent Ready** - All context for implementation  
✅ **Parallel Execution** - Runs 3 agents simultaneously  
✅ **Dependency Mapping** - Identifies critical path  
✅ **Complexity Scoring** - Routes to appropriate LLMs  

---

## 🚀 You're Ready!

Everything is set up and ready to go.

**Start here:**
```bash
claude-code --prompt-file prompts/orchestrator.md
```

**Questions?** Check the documentation:
- README.md - Full documentation
- QUICK_START.md - Step-by-step guide
- FILE_STRUCTURE.md - Find files

---

## 📞 Support

If you encounter issues:

1. **Check the documentation** - Most answers are in README.md or QUICK_START.md
2. **Review the quality report** - Shows what went wrong
3. **Check the agent prompts** - Each has detailed instructions
4. **Review the schemas** - Define expected output format

---

**Ready to generate production-ready tasks?** 🚀

```bash
claude-code --prompt-file prompts/orchestrator.md
```

