# AI Task Generation System

An intelligent multi-agent system that transforms PRDs (Product Requirements Documents) and Architecture documents into production-ready, AI-agent-executable tasks.

## 🎯 Purpose

This system helps software agencies:
- Generate well-organized tasks from PRDs and architecture docs
- Ensure tasks align with architectural decisions
- Create tasks with proper context for AI coding agents
- Include comprehensive test cases and acceptance criteria
- Assign appropriate LLMs based on task complexity
- Follow Agile best practices (Epics → User Stories → Tasks)

## 🏗️ Architecture

The system uses **Claude Code CLI** with multiple specialized subagents:

1. **Research Agent** - Gathers tech stack best practices (runs in background)
2. **Architect Agent** - Validates architecture alignment
3. **Business Analyst Agent** - Creates epics from PRD
4. **Story Writer Agent** - Breaks epics into INVEST-compliant user stories
5. **Tech Lead Agent** - Decomposes stories into technical tasks
6. **Dependency Mapper Agent** - Maps task dependencies and execution order
7. **Test Strategist Agent** - Adds comprehensive test cases
8. **Complexity Analyzer Agent** - Scores complexity and recommends LLMs
9. **Context Builder Agent** - Adds implementation context
10. **Quality Auditor Agent** - Final validation and conflict detection

## 📁 Project Structure

```
task-generator/
├── prompts/                          # Agent system prompts
│   ├── orchestrator.md              # Master coordinator (START HERE)
│   ├── research-agent.md
│   ├── architect-agent.md
│   ├── ba-agent.md
│   ├── story-writer-agent.md
│   ├── tech-lead-agent.md
│   ├── dependency-mapper-agent.md
│   ├── test-strategist-agent.md
│   ├── complexity-analyzer-agent.md
│   ├── context-builder-agent.md
│   └── quality-auditor-agent.md
│
├── schemas/                          # JSON schemas for validation
│   ├── research-context.schema.json
│   ├── architecture-constraints.schema.json
│   ├── epics.schema.json
│   ├── user-stories.schema.json
│   ├── tasks.schema.json
│   ├── dependencies.schema.json
│   ├── complexity-scores.schema.json
│   └── quality-report.schema.json
│
├── inputs/                           # Your input documents
│   ├── PRD.md                       # Product Requirements Document
│   └── Architecture.md              # Technical Architecture Document
│
└── outputs/                          # Generated files (created during execution)
    ├── research-context.json
    ├── architecture-constraints.json
    ├── epics.json
    ├── user-stories.json
    ├── technical-tasks.json
    ├── task-dependencies.json
    ├── test-cases.json
    ├── complexity-scores.json
    ├── task-contexts.json
    ├── enriched-tasks.json
    ├── quality-report.json
    ├── final-tasks.json             # FINAL OUTPUT (AI-agent ready)
    └── execution-plan.md             # Human-readable summary
```

## 🚀 How to Use

### Prerequisites

1. Install Claude Code CLI
2. Have your PRD and Architecture documents ready

### Step 1: Prepare Input Documents

Create two files in the `inputs/` directory:

**`inputs/PRD.md`** - Your Product Requirements Document containing:
- Product goals and objectives
- User personas
- Features and requirements
- Success metrics
- Constraints

**`inputs/Architecture.md`** - Your Technical Architecture Document containing:
- Tech stack (frontend, backend, database)
- Architectural patterns
- Integration points
- Non-functional requirements
- Security considerations

### Step 2: Run the Orchestrator

```bash
claude-code --prompt-file prompts/orchestrator.md
```

The orchestrator will:
1. Guide you through 8 phases
2. Show progress after each phase
3. Wait for your confirmation before proceeding
4. Generate all intermediate and final outputs

### Step 3: Review Outputs

After completion, check:
- `outputs/final-tasks.json` - Complete task list for AI agents
- `outputs/execution-plan.md` - Human-readable summary
- `outputs/quality-report.json` - Quality metrics and issues

## 📊 Workflow Phases

### Phase 0: Initialization
- Validates input files exist
- Spawns Research Agent (background)

### Phase 1: Architecture Validation
- Validates architecture document
- Extracts tech stack and constraints
- Identifies architectural patterns

### Phase 2: Epic Generation
- Analyzes PRD
- Creates epics with business value
- Maps to user personas

### Phase 3: User Story Creation
- Breaks epics into user stories
- Ensures INVEST compliance
- Adds acceptance criteria

### Phase 4: Task Decomposition
- Decomposes stories into technical tasks
- Adds implementation steps
- Identifies files to modify

### Phase 5: Dependency Mapping
- Maps task dependencies
- Validates no circular dependencies
- Identifies parallel execution groups

### Phase 6: Enrichment (PARALLEL)
- Adds test cases (Test Strategist)
- Scores complexity (Complexity Analyzer)
- Adds implementation context (Context Builder)

### Phase 7: Quality Validation
- Validates completeness
- Checks architecture alignment
- Detects conflicts
- Generates quality score

### Phase 8: Finalization
- Generates final task list
- Creates execution plan
- Produces summary report

## 🎯 Output Format

### Final Tasks JSON

Each task includes:
- **Identifiers**: task_id, story_id, epic_id
- **Description**: title, description, acceptance criteria
- **Implementation**: step-by-step guide, files to modify, API contracts
- **Testing**: unit tests, integration tests, edge cases
- **Complexity**: level, recommended LLM, estimated hours
- **Dependencies**: prerequisite tasks
- **Context**: code examples, architectural notes, environment setup

### Quality Report

Includes:
- Overall quality score (0-100)
- Completeness validation
- Architecture alignment check
- Dependency validation
- Test coverage analysis
- AI readiness assessment
- Critical issues and recommendations

## 🤖 LLM Recommendations

The system recommends LLMs based on complexity:

- **SIMPLE** → GPT-4o-mini, Claude Haiku (< 50 LOC, basic CRUD)
- **MEDIUM** → GPT-4o, Claude Sonnet 3.5 (50-200 LOC, business logic)
- **COMPLEX** → Claude Sonnet 4.5 (200-500 LOC, algorithms, security)
- **EXPERT** → Claude Opus, o1-preview (500+ LOC, architecture, novel problems)

## ✅ Quality Criteria

Tasks are considered production-ready when:
- ✅ Quality score >= 90%
- ✅ All tasks have acceptance criteria
- ✅ All tasks have test cases
- ✅ No circular dependencies
- ✅ Architecture alignment validated
- ✅ All tasks have sufficient context for AI agents
- ✅ Complexity and LLM assignments complete

## 🔧 Customization

### Adding New Agents

1. Create prompt file in `prompts/[agent-name].md`
2. Define output schema in `schemas/[output-name].schema.json`
3. Add agent to orchestrator workflow
4. Update this README

### Modifying Schemas

Edit JSON schema files in `schemas/` to change output structure.
Ensure agents are updated to match new schemas.

### Adjusting Quality Thresholds

Edit `prompts/quality-auditor-agent.md` to change:
- Minimum quality score (default: 90%)
- Validation rules
- Critical issue definitions

## 📝 Example Usage

```bash
# 1. Prepare your documents
# Create inputs/PRD.md and inputs/Architecture.md

# 2. Run the orchestrator
claude-code --prompt-file prompts/orchestrator.md

# 3. Follow the prompts
# The system will guide you through each phase
# Review outputs and confirm to proceed

# 4. Get your results
# Check outputs/final-tasks.json for AI-ready tasks
# Check outputs/execution-plan.md for human summary
```

## 🎓 Best Practices

1. **PRD Quality**: Ensure your PRD is detailed and unambiguous
2. **Architecture Clarity**: Clearly define tech stack and patterns
3. **Review Each Phase**: Don't skip phase confirmations
4. **Check Quality Report**: Address issues before proceeding
5. **Human Review**: Always review EXPERT and HIGH RISK tasks

## 🐛 Troubleshooting

**Issue**: Agent fails with schema validation error
- **Solution**: Check that output matches schema exactly

**Issue**: Quality score < 90%
- **Solution**: Review quality report, fix issues, re-run quality check

**Issue**: Circular dependencies detected
- **Solution**: Review dependency mapper output, break circular chains

**Issue**: Tasks lack context
- **Solution**: Ensure Architecture.md is detailed, re-run context builder

## 📚 Additional Resources

- [Claude Code CLI Documentation](https://docs.anthropic.com/claude/docs)
- [JSON Schema Reference](https://json-schema.org/)
- [INVEST Criteria](https://en.wikipedia.org/wiki/INVEST_(mnemonic))
- [Agile User Stories](https://www.atlassian.com/agile/project-management/user-stories)

## 🤝 Contributing

To improve this system:
1. Test with real PRDs and Architecture docs
2. Refine agent prompts based on output quality
3. Add new agents for specific needs
4. Share learnings and improvements

## 📄 License

[Your License Here]

---

**Ready to generate production-ready tasks? Start with `claude-code --prompt-file prompts/orchestrator.md`**

