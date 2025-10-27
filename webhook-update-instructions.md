# Webhook Endpoint Update Instructions

## Overview

This document provides detailed instructions for updating the CRM webhook endpoints to properly align with our AI task generation system's data schemas. The webhooks need to handle the specific data formats and transformations from our orchestrator system.

## Current System Architecture

Our AI task generation system produces the following output files:
- `final-tasks.json` - Complete project data
- `epics.json` - Business epics
- `user-stories.json` - User stories in INVEST format
- `technical-tasks.json` - Implementation tasks with detailed specs
- `test-cases.json` or `test-strategies.json` - Test documentation

## Required Updates

### 1. Projects Endpoint Enhancement

**Current**: Basic project summary
**Required**: Enhanced project summary with execution metrics

**Endpoint**: `POST /api/webhook/projects`

#### Input Schema Changes:
```json
{
  "project_summary": {
    "project_name": "string (required)",
    "project_description": "string (required)",
    "overall_quality_score": "number (0-100)",
    "quality_status": "string (PRODUCTION_READY|NEEDS_REVIEW|DRAFT)",
    "total_phases": "number",
    "phase_status": "string (COMPLETED|IN_PROGRESS|PENDING)"
  },
  "execution_plan": {
    "total_tasks": "number",
    "total_estimated_hours": "number",
    "critical_path_duration": "number (in days)",
    "parallel_execution_opportunity": "number (percentage)",
    "speedup_factor": "number",
    "recommended_team_size": "number",
    "skill_requirements": {
      "senior_developers": "number",
      "specialist": "number",
      "mid_level_developers": "number"
    }
  },
  "key_findings": {
    "architecture_status": "string",
    "complexity_profile": "string",
    "security_posture": "string",
    "performance_targets": "string"
  }
}
```

#### Database Changes Needed:
```sql
-- Add to projects table
ALTER TABLE projects ADD COLUMN quality_status VARCHAR(20);
ALTER TABLE projects ADD COLUMN total_phases INTEGER;
ALTER TABLE projects ADD COLUMN phase_status VARCHAR(20);
ALTER TABLE projects ADD COLUMN total_tasks INTEGER;
ALTER TABLE projects ADD COLUMN total_estimated_hours DECIMAL(8,2);
ALTER TABLE projects ADD COLUMN critical_path_duration DECIMAL(5,2);
ALTER TABLE projects ADD COLUMN parallel_execution_opportunity DECIMAL(5,2);
ALTER TABLE projects ADD COLUMN speedup_factor DECIMAL(3,2);
ALTER TABLE projects ADD COLUMN recommended_team_size INTEGER;
ALTER TABLE projects ADD COLUMN architecture_status TEXT;
ALTER TABLE projects ADD COLUMN complexity_profile TEXT;
ALTER TABLE projects ADD COLUMN security_posture TEXT;
ALTER TABLE projects ADD COLUMN performance_targets TEXT;
```

### 2. Epics Endpoint Enhancement

**Current**: Basic epic fields
**Required**: Additional fields for personas, dependencies, and success metrics

**Endpoint**: `POST /api/webhook/epics`

#### Input Schema Changes:
```json
{
  "project_id": "string (UUID, required)",
  "epics": [
    {
      "epic_id": "string (EP-XXX format, required)",
      "title": "string (required)",
      "description": "string (required)",
      "business_value": "string (required)",
      "user_personas": ["string"], // NEW - Array of user personas
      "acceptance_criteria": ["string"],
      "estimated_complexity": "string (XS|S|M|L|XL|XXL)",
      "priority": "string (critical|high|medium|low)",
      "dependencies": ["string"], // NEW - Array of epic IDs
      "success_metrics": ["string"] // NEW - Success measurement criteria
    }
  ]
}
```

#### Database Changes Needed:
```sql
-- Create user_personas table
CREATE TABLE epic_personas (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  epic_id UUID REFERENCES epics(id),
  persona VARCHAR(100) NOT NULL,
  created_at TIMESTAMP DEFAULT NOW()
);

-- Create epic_dependencies table
CREATE TABLE epic_dependencies (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  epic_id UUID REFERENCES epics(id),
  depends_on_epic_id UUID REFERENCES epics(id),
  created_at TIMESTAMP DEFAULT NOW()
);

-- Create epic_success_metrics table
CREATE TABLE epic_success_metrics (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  epic_id UUID REFERENCES epics(id),
  metric TEXT NOT NULL,
  created_at TIMESTAMP DEFAULT NOW()
);

-- Add to epics table
ALTER TABLE epics ADD COLUMN business_value TEXT;
```

### 3. User Stories Endpoint Major Update

**Current**: Basic story fields
**Required**: Complete INVEST format with structured acceptance criteria

**Endpoint**: `POST /api/webhook/user-stories`

#### Input Schema Changes:
```json
{
  "project_id": "string (UUID, required)",
  "user_stories": [
    {
      "story_id": "string (US-XXX format, required)",
      "epic_id": "string (EP-XXX format, required)",
      "title": "string (required)",
      "description": "string", // NEW - Extracted from user_story field
      "persona": "string", // NEW - Extracted from "As a [persona]" pattern
      "acceptance_criteria": [ // NEW - Structured format
        {
          "scenario": "string",
          "given": "string",
          "when": "string",
          "then": "string"
        }
      ],
      "technical_notes": {
        "considerations": ["string"],
        "dependencies": ["string"],
        "performance_notes": "string",
        "security_notes": "string"
      },
      "story_points": "number", // NEW
      "estimated_hours": "number", // NEW
      "priority": "string (critical|high|medium|low)",
      "invest_validation": { // NEW
        "independent": "boolean",
        "negotiable": "boolean",
        "valuable": "boolean",
        "estimable": "boolean",
        "small": "boolean",
        "testable": "boolean"
      },
      "definition_of_done": ["string"] // NEW
    }
  ]
}
```

#### Database Changes Needed:
```sql
-- Update user_stories table
ALTER TABLE user_stories ADD COLUMN description TEXT;
ALTER TABLE user_stories ADD COLUMN persona VARCHAR(100);
ALTER TABLE user_stories ADD COLUMN story_points INTEGER;
ALTER TABLE user_stories ADD COLUMN estimated_hours DECIMAL(5,2);
ALTER TABLE user_stories ADD COLUMN invest_independent BOOLEAN;
ALTER TABLE user_stories ADD COLUMN invest_negotiable BOOLEAN;
ALTER TABLE user_stories ADD COLUMN invest_valuable BOOLEAN;
ALTER TABLE user_stories ADD COLUMN invest_estimable BOOLEAN;
ALTER TABLE user_stories ADD COLUMN invest_small BOOLEAN;
ALTER TABLE user_stories ADD COLUMN invest_testable BOOLEAN;

-- Drop and recreate acceptance_criteria table for structured format
DROP TABLE IF EXISTS user_story_acceptance_criteria;
CREATE TABLE user_story_acceptance_criteria (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  story_id UUID REFERENCES user_stories(id),
  scenario VARCHAR(200),
  given_text TEXT,
  when_text TEXT,
  then_text TEXT,
  created_at TIMESTAMP DEFAULT NOW()
);

-- Create technical_notes table
CREATE TABLE story_technical_notes (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  story_id UUID REFERENCES user_stories(id),
  consideration TEXT,
  dependency VARCHAR(50),
  performance_note TEXT,
  security_note TEXT,
  created_at TIMESTAMP DEFAULT NOW()
);

-- Create definition_of_done table
CREATE TABLE story_definition_of_done (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  story_id UUID REFERENCES user_stories(id),
  checklist_item TEXT NOT NULL,
  created_at TIMESTAMP DEFAULT NOW()
);
```

### 4. Technical Tasks Endpoint Enhancement

**Current**: Basic task fields
**Required**: Detailed technical specifications with file operations

**Endpoint**: `POST /api/webhook/technical-tasks`

#### Input Schema Changes:
```json
{
  "project_id": "string (UUID, required)",
  "tasks": [
    {
      "task_id": "string (TASK-XXX format, required)",
      "story_id": "string (US-XXX format, required)",
      "epic_id": "string (EP-XXX format, required)",
      "title": "string (required)",
      "description": "string (required)",
      "branch_name": "string (feature/xxx format, required)",
      "acceptance_criteria": ["string"],
      "implementation_steps": ["string"],
      "files_to_create": [ // NEW
        {
          "path": "string",
          "action": "create",
          "description": "string"
        }
      ],
      "files_to_modify": [ // NEW
        {
          "path": "string",
          "action": "modify",
          "description": "string"
        }
      ],
      "api_contracts": [ // NEW - Enhanced
        {
          "endpoint": "string",
          "request_body": "object",
          "response_success": {
            "status": "number",
            "body": "object"
          }
        }
      ],
      "estimated_hours": "number",
      "complexity": "string (SIMPLE|MEDIUM|COMPLEX|EXPERT)",
      "technical_notes": {
        "patterns": "string",
        "considerations": ["string"],
        "security_notes": "string",
        "performance_notes": "string"
      }
    }
  ]
}
```

#### Database Changes Needed:
```sql
-- Create task_files table
CREATE TABLE task_files (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  task_id UUID REFERENCES technical_tasks(id),
  file_path VARCHAR(500) NOT NULL,
  action VARCHAR(20) NOT NULL, -- 'create' or 'modify'
  description TEXT,
  created_at TIMESTAMP DEFAULT NOW()
);

-- Update api_contracts table to handle enhanced structure
ALTER TABLE api_contracts ADD COLUMN request_body JSONB;
ALTER TABLE api_contracts ADD COLUMN response_success JSONB;
ALTER TABLE api_contracts ADD COLUMN response_error JSONB;

-- Add to technical_tasks table
ALTER TABLE technical_tasks ADD COLUMN complexity VARCHAR(20);
ALTER TABLE technical_tasks ADD COLUMN technical_patterns TEXT;
ALTER TABLE technical_tasks ADD COLUMN security_notes TEXT;
ALTER TABLE technical_tasks ADD COLUMN performance_notes TEXT;
```

### 5. Test Cases Endpoint Major Update

**Current**: Basic test fields
**Required**: Detailed test cases linked to technical tasks

**Endpoint**: `POST /api/webhook/test-cases`

#### Input Schema Changes:
```json
{
  "project_id": "string (UUID, required)",
  "test_cases": [
    {
      "test_id": "string (TC-XXX-YYY format, required)",
      "task_id": "string (TASK-XXX format, required)",
      "name": "string (required)",
      "description": "string (required)",
      "test_type": "string (unit|integration|end_to_end)",
      "framework": "string (Jest|Supertest|Playwright|Mocha|etc)",
      "test_steps": ["string"],
      "expected_result": "string",
      "edge_cases": ["string"],
      "mocking": ["string"],
      "performance_requirements": ["string"] // Optional
    }
  ]
}
```

#### Database Changes Needed:
```sql
-- Update test_cases table
ALTER TABLE test_cases ADD COLUMN test_type VARCHAR(20);
ALTER TABLE test_cases ADD COLUMN framework VARCHAR(50);
ALTER TABLE test_cases ADD COLUMN expected_result TEXT;
ALTER TABLE test_cases ADD COLUMN task_id UUID REFERENCES technical_tasks(id);

-- Create test_steps table
CREATE TABLE test_steps (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  test_case_id UUID REFERENCES test_cases(id),
  step_order INTEGER NOT NULL,
  step_description TEXT NOT NULL,
  created_at TIMESTAMP DEFAULT NOW()
);

-- Create test_edge_cases table
CREATE TABLE test_edge_cases (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  test_case_id UUID REFERENCES test_cases(id),
  edge_case TEXT NOT NULL,
  created_at TIMESTAMP DEFAULT NOW()
);

-- Create test_mocking table
CREATE TABLE test_mocking (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  test_case_id UUID REFERENCES test_cases(id),
  mock_requirement TEXT NOT NULL,
  created_at TIMESTAMP DEFAULT NOW()
);

-- Create test_performance_requirements table
CREATE TABLE test_performance_requirements (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  test_case_id UUID REFERENCES test_cases(id),
  requirement TEXT NOT NULL,
  created_at TIMESTAMP DEFAULT NOW()
);
```

## Implementation Priority

### Phase 1: Core Tables (High Priority)
1. Projects table enhancements
2. User Stories table restructure
3. Technical Tasks table enhancements

### Phase 2: Supporting Tables (Medium Priority)
1. Epic dependencies and success metrics
2. Test cases detailed structure
3. File operations tracking

### Phase 3: Optional Enhancements (Low Priority)
1. Technical notes tables
2. Performance requirements
3. Advanced metrics tracking

## Validation Requirements

Each endpoint must validate:

1. **Required Fields**: All required fields present and properly formatted
2. **ID Formats**: Ensure epic_id, story_id, task_id formats match patterns
3. **References**: All referenced IDs exist in database
4. **Relationship Integrity**: Maintain proper parent-child relationships
5. **Data Types**: Ensure all data matches expected types and ranges

## Error Handling

Each endpoint should return:

```json
{
  "success": boolean,
  "message": string,
  "results": [
    {
      "id": "UUID",
      "localId": "string",
      "action": "created|updated|failed",
      "error": "string (if failed)"
    }
  ],
  "errors": [
    {
      "item": "string",
      "error": "string"
    }
  ],
  "summary": {
    "total": number,
    "created": number,
    "updated": number,
    "failed": number
  }
}
```

## Testing Requirements

1. **Unit Tests**: Test all new database operations
2. **Integration Tests**: Test complete webhook flows
3. **Data Validation Tests**: Test schema validation
4. **Relationship Tests**: Test all ID references and relationships
5. **Error Handling Tests**: Test error scenarios and recovery

## Rollout Plan

1. **Database Migration**: Run all SQL changes in sequence
2. **API Updates**: Update each webhook endpoint
3. **Testing**: Test with sample data from our system
4. **Documentation**: Update API documentation
5. **Monitoring**: Add logging and monitoring for new endpoints

## Sample Data for Testing

Use the sample data provided in our `webhooks.md` document to test the updated endpoints. Our CRM integration agent will send data in the exact formats specified in this document.

## Questions for Developer

1. Do you need any clarification on the data structures?
2. Are there any existing constraints that might conflict with these changes?
3. What's the estimated timeline for these updates?
4. Do you need any sample data from our system for testing?

## Contact

For any questions about these requirements, contact:
- AI System Architect: [Your contact info]
- Project Manager: [PM contact info]

---

**Note**: These changes are critical for the proper functioning of our AI task generation system. Please prioritize these updates as they will enable automatic synchronization of AI-generated project data into the CRM system.