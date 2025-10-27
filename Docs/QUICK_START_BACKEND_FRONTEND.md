# 🚀 Quick Start - Backend/Frontend Workflow

## 5-Minute Setup

### Step 1: Create PRD and Architecture Files (2 min)
```bash
# Copy PRD templates
cp inputs/Backend_PRD.template.md inputs/Backend_PRD.md
cp inputs/Frontend_PRD.template.md inputs/Frontend_PRD.md

# Copy Architecture templates
cp inputs/Backend_Architecture.template.md inputs/Backend_Architecture.md
cp inputs/Frontend_Architecture.template.md inputs/Frontend_Architecture.md

# Edit with your content
nano inputs/Backend_PRD.md
nano inputs/Frontend_PRD.md
nano inputs/Backend_Architecture.md
nano inputs/Frontend_Architecture.md
```

### Step 2: Run Backend Tasks (1 min)
```bash
claude-code --prompt-file prompts/orchestrator-backend-frontend.md
```

**When prompted:**
- Select: **Backend mode**
- Wait for completion
- Output: `Backend_outputs/`

### Step 3: Run Frontend Tasks (1 min)
```bash
claude-code --prompt-file prompts/orchestrator-backend-frontend.md
```

**When prompted:**
- Select: **Frontend mode**
- System checks for `Backend_outputs/backend-api-summary.json`
- Wait for completion
- Output: `Frontend_outputs/`

### Step 4: Review Results (1 min)
```bash
# Backend tasks
cat Backend_outputs/final-tasks.json

# Frontend tasks
cat Frontend_outputs/final-tasks.json

# Backend API summary (for frontend reference)
cat Backend_outputs/backend-api-summary.json
```

---

## 📋 What Each Mode Does

### Backend Mode
1. ✅ Reads `Backend_PRD.md`
2. ✅ Generates backend epics
3. ✅ Generates backend user stories
4. ✅ Generates backend tasks (with branch names)
5. ✅ Maps dependencies
6. ✅ Enriches with tests, complexity, context
7. ✅ Validates quality
8. ✅ **Generates API Summary** (for frontend)
9. ✅ Creates execution plan

**Output**: `Backend_outputs/`

### Frontend Mode
1. ✅ Reads `Frontend_PRD.md`
2. ✅ **Checks for backend API summary**
3. ✅ Generates frontend epics
4. ✅ Generates frontend user stories
5. ✅ Generates frontend tasks (with branch names)
6. ✅ Maps dependencies
7. ✅ Enriches with tests, complexity, context
8. ✅ Validates quality
9. ✅ Creates execution plan

**Output**: `Frontend_outputs/`

---

## 🎯 Task Structure

Each task includes:

```json
{
  "task_id": "TASK-001",
  "title": "Create User model and database schema",
  "branch_name": "feature/user-auth-schema",
  "estimated_hours": 4,
  "description": "...",
  "acceptance_criteria": [...],
  "implementation_steps": [...],
  "api_contracts": [...],
  "database_changes": [...],
  "dependencies": [...]
}
```

**Key Features:**
- ✅ Branch name included (ready for git)
- ✅ 4-8 hours ideal size
- ✅ Clear acceptance criteria
- ✅ Step-by-step implementation
- ✅ API contracts (if applicable)
- ✅ Database changes (if applicable)

---

## 📁 Output Files

### Backend_outputs/
```
final-tasks.json          ← Production-ready backend tasks
execution-plan.md         ← Human-readable plan
backend-api-summary.json  ← APIs for frontend (NEW!)
quality-report.json       ← Quality metrics
technical-tasks.json      ← Detailed tasks
task-dependencies.json    ← Dependency graph
test-cases.json          ← Test cases
complexity-scores.json   ← Complexity analysis
```

### Frontend_outputs/
```
final-tasks.json         ← Production-ready frontend tasks
execution-plan.md        ← Human-readable plan
quality-report.json      ← Quality metrics
technical-tasks.json     ← Detailed tasks
task-dependencies.json   ← Dependency graph
test-cases.json         ← Test cases
complexity-scores.json  ← Complexity analysis
```

---

## 🔄 Workflow Diagram

```
Backend_PRD.md ──────────┐
                         ├─→ Run Backend Mode ──→ Backend_outputs/
Backend_Architecture.md ─┤                        ├─ final-tasks.json
                         │                        ├─ backend-api-summary.json ✨
                         └────────────────────────┘
                                                  │
                                                  ▼
Frontend_PRD.md ──────────┐                   [Check API Summary]
                          ├─→ Run Frontend Mode ──→ Frontend_outputs/
Frontend_Architecture.md ─┤                        ├─ final-tasks.json
                          │                        └─ execution-plan.md
                          └────────────────────────┘
```

---

## ✨ Key Improvements

### Task Sizing
- **Before**: Tasks could be 0.5-40 hours (inconsistent)
- **After**: Tasks are 4-8 hours (ideal), split if > 16h, merge if < 2h

### Branch Management
- **Before**: No branch names in tasks
- **After**: Every task has branch name (e.g., `feature/user-auth-schema`)

### Frontend Context
- **Before**: Frontend didn't know what backend APIs existed
- **After**: Frontend has `backend-api-summary.json` with all APIs

### Workflow
- **Before**: All tasks generated together (mixed backend/frontend)
- **After**: Backend first, then frontend (cleaner separation)

---

## 🎓 Example: User Authentication Feature

### Backend Tasks
```
TASK-001: Create User model and database schema
  Branch: feature/user-auth-schema
  Hours: 4
  
TASK-002: Implement registration API endpoint
  Branch: feature/user-auth-registration
  Hours: 6
  
TASK-003: Implement login API endpoint
  Branch: feature/user-auth-login
  Hours: 5
```

### Backend API Summary (for Frontend)
```json
{
  "apis": [
    {
      "endpoint": "/api/auth/register",
      "method": "POST",
      "description": "Register new user",
      "request_schema": {...},
      "response_schema": {...}
    },
    {
      "endpoint": "/api/auth/login",
      "method": "POST",
      "description": "Login user",
      "request_schema": {...},
      "response_schema": {...}
    }
  ]
}
```

### Frontend Tasks
```
TASK-001: Create registration form
  Branch: feature/auth-registration-form
  Hours: 4
  Uses API: /api/auth/register
  
TASK-002: Create login form
  Branch: feature/auth-login-form
  Hours: 4
  Uses API: /api/auth/login
```

---

## 🚀 Ready to Go!

**Your new workflow is ready to use!**

### Next Steps:
1. ✅ Create Backend_PRD.md
2. ✅ Create Frontend_PRD.md
3. ✅ Create Architecture.md
4. ✅ Run backend mode
5. ✅ Run frontend mode
6. ✅ Use tasks with AI agents

---

## 📞 Files Reference

| File | Purpose |
|------|---------|
| `prompts/orchestrator-backend-frontend.md` | Main orchestrator |
| `.claude/agents/api-summary-agent.md` | API summary generator |
| `schemas/backend-api-summary.schema.json` | API summary schema |
| `inputs/Backend_PRD.template.md` | Backend PRD template |
| `inputs/Frontend_PRD.template.md` | Frontend PRD template |
| `.claude/agents/tech-lead-agent.md` | Updated with branch names |
| `schemas/tasks.schema.json` | Updated with branch_name field |

---

**Let's build something amazing!** 🎉

