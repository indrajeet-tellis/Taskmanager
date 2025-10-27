# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## System Overview

This is an **AI Task Generation System** that transforms PRDs and Architecture documents into production-ready, AI-agent-executable tasks using Claude Code CLI with multi-agent orchestration.

## Common Development Tasks

### Running the System

**Primary Command:**
```bash
# Execute the main orchestrator
claude-code --prompt-file prompts/orchestrator.md
```

**Quick Start:**
```bash
# 1. Prepare input documents from templates
cp inputs/PRD.template.md inputs/PRD.md
cp inputs/Architecture.template.md inputs/Architecture.md

# 2. Edit the documents with your content
nano inputs/PRD.md
nano inputs/Architecture.md

# 3. Run the system
claude-code --prompt-file prompts/orchestrator.md
```

### Checking Outputs

After running the system, review these key files:
```bash
# Production-ready tasks for AI agents
cat outputs/final-tasks.json

# Human-readable execution plan
cat outputs/execution-plan.md

# Quality metrics and validation
cat outputs/quality-report.json
```

### Testing Individual Agents

To test specific agents during development:
```bash
# Research Agent (runs in background during Phase 0)
claude-code --prompt-file prompts/research-agent.md

# Architect Agent (Phase 1)
claude-code --prompt-file prompts/architect-agent.md

# Business Analyst Agent (Phase 2)
claude-code --prompt-file prompts/ba-agent.md

# Story Writer Agent (Phase 3)
claude-code --prompt-file prompts/story-writer-agent.md

# Tech Lead Agent (Phase 4)
claude-code --prompt-file prompts/tech-lead-agent.md

# Dependency Mapper Agent (Phase 5)
claude-code --prompt-file prompts/dependency-mapper-agent.md

# Test Strategist Agent (Phase 6 - parallel)
claude-code --prompt-file prompts/test-strategist-agent.md

# Complexity Analyzer Agent (Phase 6 - parallel)
claude-code --prompt-file prompts/complexity-analyzer-agent.md

# Context Builder Agent (Phase 6 - parallel)
claude-code --prompt-file prompts/context-builder-agent.md

# Quality Auditor Agent (Phase 7)
claude-code --prompt-file prompts/quality-auditor-agent.md
```

## Architecture & Design

### Multi-Agent Workflow

The system follows an 8-phase sequential workflow with parallel execution in Phase 6:

1. **Phase 0**: Initialization (spawn Research Agent asynchronously)
2. **Phase 1**: Architecture Validation
3. **Phase 2**: Epic Generation
4. **Phase 3**: User Story Creation
5. **Phase 4**: Task Decomposition
6. **Phase 5**: Dependency Mapping
7. **Phase 6**: Enrichment (3 agents in parallel: Test Strategist, Complexity Analyzer, Context Builder)
8. **Phase 7**: Quality Validation
9. **Phase 8**: Finalization

### Key Design Patterns

- **Schema-Driven**: All agent outputs must conform to JSON schemas in `/schemas/`
- **Human-in-the-Loop**: Each phase requires user confirmation before proceeding
- **Quality Gates**: System requires 90%+ quality score to proceed
- **Context Preservation**: Each agent has access to all previous outputs
- **LLM Routing**: Tasks are routed to appropriate LLMs based on complexity

### File Structure Conventions

```
task-generator/
├── prompts/                    # Agent system prompts (11 files)
│   ├── orchestrator.md        # Master coordinator - main entry point
│   ├── research-agent.md       # Tech stack best practices
│   ├── architect-agent.md      # Architecture validation
│   ├── ba-agent.md           # Business analysis & epics
│   ├── story-writer-agent.md  # INVEST-compliant user stories
│   ├── tech-lead-agent.md     # Technical task decomposition
│   ├── dependency-mapper-agent.md # Task dependency mapping
│   ├── test-strategist-agent.md # Test case generation
│   ├── complexity-analyzer-agent.md # Complexity scoring & LLM routing
│   ├── context-builder-agent.md # Implementation context
│   └── quality-auditor-agent.md # Final validation
├── schemas/                   # JSON validation schemas (8 files)
│   ├── research-context.schema.json
│   ├── architecture-constraints.schema.json
│   ├── epics.schema.json
│   ├── user-stories.schema.json
│   ├── tasks.schema.json
│   ├── dependencies.schema.json
│   ├── complexity-scores.schema.json
│   └── quality-report.schema.json
├── inputs/                    # User input documents
│   ├── PRD.template.md        # PRD template
│   ├── Architecture.template.md # Architecture template
│   ├── PRD.md               # Actual PRD (user creates)
│   └── Architecture.md      # Actual architecture (user creates)
└── outputs/                   # Generated files (created during execution)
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
    ├── final-tasks.json      # Primary AI-agent ready output
    └── execution-plan.md    # Human-readable summary
```

## Key Configuration

### Quality Thresholds

- **Minimum Quality Score**: 90% (configured in `quality-auditor-agent.md`)
- **Test Coverage Requirement**: 100% of tasks must have test cases
- **Dependency Validation**: No circular dependencies allowed

### LLM Assignment Rules

Tasks are classified and routed based on complexity:

- **SIMPLE** (< 50 LOC, basic CRUD): GPT-4o-mini, Claude Haiku
- **MEDIUM** (50-200 LOC, business logic): GPT-4o, Claude Sonnet 3.5
- **COMPLEX** (200-500 LOC, algorithms/security): Claude Sonnet 4.5
- **EXPERT** (500+ LOC, architecture): Claude Opus, o1-preview

### Task Complexity Factors

Each task is evaluated on:
- Algorithmic complexity
- Business logic complexity
- Integration complexity
- Testing difficulty
- Number of files involved
- External dependencies

## Agent Development Guidelines

### Creating New Agents

1. **Prompt File**: Create `prompts/[agent-name].md`
2. **Schema**: Define `schemas/[output-name].schema.json`
3. **Integration**: Add to orchestrator workflow in `prompts/orchestrator.md`
4. **Testing**: Test with sample inputs and validate schema compliance

### Agent Prompt Template

```markdown
# [Agent Name] Agent

You are a **[Role Description]** specializing in [specific expertise].

## YOUR ROLE
[Describe what this agent does and why it's important]

## INPUT
Read: [input file(s)]

## OUTPUT
Generate: [output file]
Must conform to: [schema file]

## INSTRUCTIONS
### 1. [Main Task 1]
[Detailed instructions]

### 2. [Main Task 2]
[Detailed instructions]

## OUTPUT FORMAT
[Show example JSON structure]

## QUALITY CRITERIA
Your output must:
- ✅ [Criterion 1]
- ✅ [Criterion 2]

## EXECUTION
1. [Step 1]
2. [Step 2]

Begin [task name] now.
```

### Schema Development Patterns

- Use JSON Schema Draft 7
- Include `$schema` reference
- Add descriptive titles and descriptions
- Define required fields explicitly
- Use patterns for ID validation (e.g., `^TASK-[0-9]{3,}$`)
- Include metadata sections with timestamps and generator info

## Input Document Requirements

### PRD.md Requirements

- Product overview and goals
- User personas and their needs
- Features with detailed descriptions
- Functional and non-functional requirements
- Success metrics and constraints

### Architecture.md Requirements

- Complete tech stack (frontend, backend, database, infrastructure)
- Architectural patterns and justification
- Integration points and external services
- Non-functional requirements (performance, security, scalability)
- Environment and deployment considerations

## Output Validation

### Quality Report Structure

The final quality report includes:
- **Overall quality score** (0-100)
- **Completeness validation** (all required fields present)
- **Architecture alignment** (tasks follow defined patterns)
- **Dependency validation** (no circular dependencies)
- **Test coverage analysis** (all tasks have test cases)
- **AI readiness assessment** (sufficient context for implementation)
- **Critical issues** requiring human review
- **Recommendations** for improvement

### Final Tasks Format

Each task in `final-tasks.json` includes:
- **Identifiers**: task_id, story_id, epic_id
- **Description**: title, description, acceptance criteria
- **Implementation**: step-by-step guide, files to modify, API contracts
- **Testing**: unit tests, integration tests, edge cases
- **Complexity**: level, recommended LLM, estimated hours
- **Dependencies**: prerequisite tasks
- **Context**: code examples, architectural notes, environment setup

## Troubleshooting

### Common Issues

**Schema validation errors:**
- Check that agent outputs exactly match schema definitions
- Verify all required fields are present
- Ensure data types and patterns are correct

**Low quality scores (< 90%):**
- Review `outputs/quality-report.json` for specific issues
- Check for missing acceptance criteria or test cases
- Verify architectural alignment

**Circular dependencies:**
- Review `outputs/task-dependencies.json`
- Break dependency chains in task definition
- Update PRD/Architecture if needed

**Missing context for AI agents:**
- Ensure Architecture.md is comprehensive
- Review `outputs/task-contexts.json`
- Add more detail to technical requirements

### Debug Commands

```bash
# Check all required files exist
ls -la prompts/ schemas/ inputs/

# Verify JSON schema compliance
# (Manual validation - check agent outputs against schemas)

# Check intermediate outputs
ls -la outputs/

# Review quality issues
cat outputs/quality-report.json | jq '.critical_issues'
```

## Best Practices

### For System Users

1. **Start Small**: Test with a simple PRD (2-3 features) first
2. **Complete Documentation**: Fill out PRD.md and Architecture.md thoroughly
3. **Review Each Phase**: Don't skip confirmations - review outputs before proceeding
4. **Quality First**: Address quality issues before implementation
5. **Human Review**: Always review EXPERT and HIGH RISK tasks

### For System Developers

1. **Schema-First**: Design schemas before agent prompts
2. **Specific Prompts**: Be specific about expected outputs
3. **Error Handling**: Include validation and error recovery in orchestrator
4. **Parallel Processing**: Leverage Phase 6 parallel execution for performance
5. **Quality Gates**: Maintain high standards with 90% threshold

## System Capabilities

### What the System Does Well

- ✅ Generate production-ready technical tasks
- ✅ Ensure INVEST-compliant user stories
- ✅ Map complex dependencies
- ✅ Provide comprehensive test cases
- ✅ Route tasks to appropriate LLMs
- ✅ Validate architectural alignment
- ✅ Generate implementation context

### System Limitations

- ❌ Cannot execute code or generate actual implementations
- ❌ Requires well-structured PRD and Architecture documents
- ❌ Quality depends on input quality
- ❌ May require human review for complex tasks
- ❌ Cannot validate external system compatibility

## Integration with AI Coding Agents

The `final-tasks.json` output is designed to be consumed by AI coding agents. Each task contains:

- **Complete context** for implementation
- **Step-by-step** implementation guide
- **Test cases** for validation
- **Dependencies** and execution order
- **LLM recommendation** based on complexity

Tasks can be processed individually or in parallel execution groups as defined in the dependency mapping.