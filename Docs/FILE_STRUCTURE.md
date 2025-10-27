# Complete File Structure

## 📁 Project Directory

```
task-generator/
│
├── 📄 README.md                          # Main documentation
├── 📄 QUICK_START.md                     # Step-by-step usage guide
├── 📄 SYSTEM_SUMMARY.md                  # Architecture overview
├── 📄 COMPLETION_SUMMARY.md              # What was created
├── 📄 FILE_STRUCTURE.md                  # This file
│
├── 📁 prompts/                           # Agent system prompts
│   ├── 📄 orchestrator.md                # Master coordinator
│   ├── 📄 research-agent.md              # Tech stack research
│   ├── 📄 architect-agent.md             # Architecture validation
│   ├── 📄 ba-agent.md                    # Epic generation
│   ├── 📄 story-writer-agent.md          # User story creation
│   ├── 📄 tech-lead-agent.md             # Task decomposition
│   ├── 📄 dependency-mapper-agent.md     # Dependency mapping
│   ├── 📄 test-strategist-agent.md       # Test case design
│   ├── 📄 complexity-analyzer-agent.md   # Complexity scoring
│   └── 📄 context-builder-agent.md       # Implementation context
│   └── 📄 quality-auditor-agent.md       # Quality validation
│
├── 📁 schemas/                           # JSON schemas for validation
│   ├── 📄 research-context.schema.json
│   ├── 📄 architecture-constraints.schema.json
│   ├── 📄 epics.schema.json
│   ├── 📄 user-stories.schema.json
│   ├── 📄 tasks.schema.json
│   ├── 📄 dependencies.schema.json
│   ├── 📄 complexity-scores.schema.json
│   └── 📄 quality-report.schema.json
│
├── 📁 inputs/                            # Your input documents
│   ├── 📄 PRD.template.md                # PRD template (copy to PRD.md)
│   ├── 📄 Architecture.template.md       # Architecture template
│   ├── 📄 PRD.md                         # Your PRD (create from template)
│   └── 📄 Architecture.md                # Your architecture (create from template)
│
└── 📁 outputs/                           # Generated files (created at runtime)
    ├── 📄 research-context.json          # Research findings
    ├── 📄 architecture-constraints.json  # Architecture validation
    ├── 📄 epics.json                     # Generated epics
    ├── 📄 user-stories.json              # Generated user stories
    ├── 📄 technical-tasks.json           # Generated technical tasks
    ├── 📄 task-dependencies.json         # Dependency mapping
    ├── 📄 test-cases.json                # Test cases
    ├── 📄 complexity-scores.json         # Complexity analysis
    ├── 📄 task-contexts.json             # Implementation context
    ├── 📄 enriched-tasks.json            # Merged enriched tasks
    ├── 📄 quality-report.json            # Quality validation report
    ├── 📄 final-tasks.json               # FINAL OUTPUT (AI-ready tasks)
    └── 📄 execution-plan.md              # Human-readable summary
```

---

## 📄 File Descriptions

### Documentation Files

#### `README.md` (Main Documentation)
- Complete system overview
- Architecture explanation
- How to use the system
- Workflow phases
- Output format
- Customization guide
- Troubleshooting

#### `QUICK_START.md` (Usage Guide)
- What you need
- How it works
- Step-by-step execution
- Data flow diagram
- Common questions
- Next steps

#### `SYSTEM_SUMMARY.md` (Architecture Overview)
- What was built
- What you have
- What you still need
- How to create remaining agents
- System flow
- Key features

#### `COMPLETION_SUMMARY.md` (What Was Created)
- All components created
- How to use
- System architecture
- What each agent does
- Key features
- Example usage

#### `FILE_STRUCTURE.md` (This File)
- Complete directory structure
- File descriptions
- File purposes
- Usage instructions

---

### Agent Prompt Files (prompts/)

#### `orchestrator.md` (Master Coordinator)
- **Purpose**: Main file you run with Claude Code CLI
- **Size**: ~500 lines
- **Coordinates**: All 10 agents through 8 phases
- **Handles**: Phase orchestration, human confirmation, error handling

#### `research-agent.md` (Tech Stack Research)
- **Purpose**: Gathers best practices for tech stack
- **Input**: Architecture.md
- **Output**: research-context.json
- **Size**: ~200 lines

#### `architect-agent.md` (Architecture Validation)
- **Purpose**: Validates architecture document
- **Input**: Architecture.md
- **Output**: architecture-constraints.json
- **Size**: ~250 lines

#### `ba-agent.md` (Epic Generation)
- **Purpose**: Creates epics from PRD
- **Input**: PRD.md, research-context.json, architecture-constraints.json
- **Output**: epics.json
- **Size**: ~250 lines

#### `story-writer-agent.md` (User Story Creation)
- **Purpose**: Breaks epics into INVEST-compliant user stories
- **Input**: epics.json, research-context.json
- **Output**: user-stories.json
- **Size**: ~300 lines

#### `tech-lead-agent.md` (Task Decomposition)
- **Purpose**: Decomposes stories into technical tasks
- **Input**: user-stories.json, architecture-constraints.json, research-context.json
- **Output**: technical-tasks.json
- **Size**: ~350 lines

#### `dependency-mapper-agent.md` (Dependency Mapping)
- **Purpose**: Maps task dependencies and execution order
- **Input**: technical-tasks.json
- **Output**: task-dependencies.json
- **Size**: ~200 lines

#### `test-strategist-agent.md` (Test Case Design)
- **Purpose**: Designs comprehensive test cases
- **Input**: technical-tasks.json
- **Output**: test-cases.json
- **Size**: ~350 lines

#### `complexity-analyzer-agent.md` (Complexity Scoring)
- **Purpose**: Scores task complexity and recommends LLMs
- **Input**: technical-tasks.json
- **Output**: complexity-scores.json
- **Size**: ~200 lines

#### `context-builder-agent.md` (Implementation Context)
- **Purpose**: Adds code examples and implementation guidance
- **Input**: technical-tasks.json, architecture-constraints.json, research-context.json
- **Output**: task-contexts.json
- **Size**: ~350 lines

#### `quality-auditor-agent.md` (Quality Validation)
- **Purpose**: Validates completeness and quality
- **Input**: enriched-tasks.json, architecture-constraints.json, PRD.md
- **Output**: quality-report.json
- **Size**: ~300 lines

---

### JSON Schema Files (schemas/)

#### `research-context.schema.json`
- Defines structure for research findings
- Fields: best_practices, libraries, patterns, testing_strategies, security, performance

#### `architecture-constraints.schema.json`
- Defines structure for architecture validation
- Fields: tech_stack, patterns, integration_points, non_functional_requirements, security

#### `epics.schema.json`
- Defines structure for epics
- Fields: epic_id, title, description, business_value, user_value, features, priority, complexity

#### `user-stories.schema.json`
- Defines structure for user stories
- Fields: story_id, title, description, acceptance_criteria, technical_notes, story_points

#### `tasks.schema.json`
- Defines structure for technical tasks
- Fields: task_id, title, description, implementation_steps, files_to_modify, api_contracts, dependencies

#### `dependencies.schema.json`
- Defines structure for dependency mapping
- Fields: execution_levels, critical_path, parallel_groups, timeline_analysis

#### `complexity-scores.schema.json`
- Defines structure for complexity analysis
- Fields: complexity_level, recommended_llm, estimated_hours, risk_level

#### `quality-report.schema.json`
- Defines structure for quality validation
- Fields: overall_quality_score, completeness_validation, architecture_alignment, test_coverage

---

### Input Template Files (inputs/)

#### `PRD.template.md` (PRD Template)
- **Purpose**: Template for Product Requirements Document
- **Sections**: Overview, Goals, Personas, Features, Requirements, Constraints, Timeline
- **Size**: ~300 lines
- **Usage**: Copy to PRD.md and fill in your content

#### `Architecture.template.md` (Architecture Template)
- **Purpose**: Template for Technical Architecture Document
- **Sections**: Tech Stack, Patterns, Integration Points, Security, Deployment, Monitoring
- **Size**: ~400 lines
- **Usage**: Copy to Architecture.md and fill in your content

#### `PRD.md` (Your PRD)
- **Purpose**: Your actual Product Requirements Document
- **Created**: By copying and editing PRD.template.md
- **Used by**: BA Agent, Quality Auditor

#### `Architecture.md` (Your Architecture)
- **Purpose**: Your actual Technical Architecture Document
- **Created**: By copying and editing Architecture.template.md
- **Used by**: Architect Agent, Tech Lead Agent, Context Builder Agent

---

### Output Files (outputs/) - Generated at Runtime

#### `research-context.json`
- **Generated by**: Research Agent
- **Contains**: Best practices, libraries, patterns, testing strategies, security, performance
- **Used by**: BA Agent, Story Writer Agent, Tech Lead Agent, Context Builder Agent

#### `architecture-constraints.json`
- **Generated by**: Architect Agent
- **Contains**: Tech stack, patterns, integration points, non-functional requirements, security
- **Used by**: Tech Lead Agent, Context Builder Agent, Quality Auditor

#### `epics.json`
- **Generated by**: BA Agent
- **Contains**: Epics with business value, personas, features, priority, complexity
- **Used by**: Story Writer Agent

#### `user-stories.json`
- **Generated by**: Story Writer Agent
- **Contains**: User stories with acceptance criteria, technical notes, story points
- **Used by**: Tech Lead Agent

#### `technical-tasks.json`
- **Generated by**: Tech Lead Agent
- **Contains**: Technical tasks with implementation steps, files, API contracts, dependencies
- **Used by**: Dependency Mapper, Test Strategist, Complexity Analyzer, Context Builder

#### `task-dependencies.json`
- **Generated by**: Dependency Mapper Agent
- **Contains**: Execution levels, critical path, parallel groups, timeline analysis
- **Used by**: Orchestrator for execution planning

#### `test-cases.json`
- **Generated by**: Test Strategist Agent
- **Contains**: Unit tests, integration tests, E2E tests, test data, coverage targets
- **Merged into**: enriched-tasks.json

#### `complexity-scores.json`
- **Generated by**: Complexity Analyzer Agent
- **Contains**: Complexity levels, recommended LLMs, estimated hours, risk levels
- **Merged into**: enriched-tasks.json

#### `task-contexts.json`
- **Generated by**: Context Builder Agent
- **Contains**: Code examples, documentation links, configuration, pitfalls, troubleshooting
- **Merged into**: enriched-tasks.json

#### `enriched-tasks.json`
- **Generated by**: Orchestrator (merges test-cases, complexity-scores, task-contexts)
- **Contains**: Complete tasks with all enrichment data
- **Used by**: Quality Auditor

#### `quality-report.json`
- **Generated by**: Quality Auditor Agent
- **Contains**: Quality scores, validation results, issues, recommendations, production readiness
- **Used by**: Orchestrator for final decision

#### `final-tasks.json` ⭐ (MAIN OUTPUT)
- **Generated by**: Orchestrator (final phase)
- **Contains**: Complete, production-ready tasks with all context
- **Format**: JSON array of tasks
- **Usage**: Feed to AI coding agents for implementation

#### `execution-plan.md` (Human-Readable Summary)
- **Generated by**: Orchestrator (final phase)
- **Contains**: Human-readable summary of tasks, timeline, dependencies
- **Format**: Markdown
- **Usage**: For project managers and team leads

---

## 🚀 How to Use These Files

### 1. **Preparation Phase**
```bash
# Copy templates
cp inputs/PRD.template.md inputs/PRD.md
cp inputs/Architecture.template.md inputs/Architecture.md

# Edit with your content
nano inputs/PRD.md
nano inputs/Architecture.md
```

### 2. **Execution Phase**
```bash
# Run the orchestrator
claude-code --prompt-file prompts/orchestrator.md

# Follow the prompts through all 8 phases
```

### 3. **Review Phase**
```bash
# Check final tasks
cat outputs/final-tasks.json

# Check quality report
cat outputs/quality-report.json

# Check execution plan
cat outputs/execution-plan.md
```

### 4. **Implementation Phase**
```bash
# Use final-tasks.json with your AI coding agents
# Each task has all context needed for implementation
```

---

## 📊 File Statistics

| Category | Count | Total Lines |
|----------|-------|------------|
| Documentation | 5 | ~1,500 |
| Agent Prompts | 10 | ~2,500 |
| JSON Schemas | 8 | ~1,000 |
| Templates | 2 | ~700 |
| **Total** | **25** | **~5,700** |

---

## ✅ Checklist

Before running the orchestrator:
- [ ] Read README.md
- [ ] Read QUICK_START.md
- [ ] Copy PRD.template.md to PRD.md
- [ ] Copy Architecture.template.md to Architecture.md
- [ ] Fill in PRD.md with your content
- [ ] Fill in Architecture.md with your content
- [ ] Verify all prompts/ files exist
- [ ] Verify all schemas/ files exist
- [ ] Create outputs/ directory (if needed)

---

## 🎯 Next Steps

1. **Review Documentation**
   - Start with README.md
   - Then read QUICK_START.md

2. **Prepare Input Documents**
   - Copy templates to PRD.md and Architecture.md
   - Fill in your content

3. **Run the System**
   - Execute: `claude-code --prompt-file prompts/orchestrator.md`
   - Follow the prompts

4. **Review Outputs**
   - Check final-tasks.json
   - Check quality-report.json
   - Check execution-plan.md

5. **Start Implementation**
   - Use final-tasks.json with AI coding agents
   - Each task has all context needed

---

**You're all set! Ready to generate production-ready tasks?** 🚀

