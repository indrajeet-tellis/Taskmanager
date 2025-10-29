# CRM Webhook Integration Documentation

This document describes the 5 webhook endpoints that receive AI-generated task data from the Task Generation System.

## Overview

The Task Generation System sends data to your CRM/Project Management system via 5 webhook endpoints in a specific sequence:

1. **Project Metadata** - Project information and configuration
2. **Epics** - Business epics and features
3. **User Stories** - User stories grouped by epic
4. **Technical Tasks** - Implementation tasks grouped by epic
5. **Test Cases** - Test cases linked to tasks

## Base URL

```
http://localhost:3001/api/webhook/
```

**Note**: Replace with your actual webhook base URL in production.

---

## Webhook 1: Project Metadata

### Endpoint
```
POST /project
```

### Description
Receives project metadata including project ID, name, description, tech stack, and file structure.

### Request Headers
```
Content-Type: application/json
```

### Request Body Schema

```json
{
  "project_id": "string (UUID v4)",
  "project_name": "string",
  "project_description": "string",
  "tech_stack": {
    "framework": "string",
    "language": "string",
    "database": "string",
    "orm": "string",
    "authentication": "string",
    "api_style": "string"
  },
  "file_structure": {
    "base_path": "string",
    "naming_conventions": ["string"],
    "folder_structure": ["string"]
  },
  "architectural_patterns": ["string"],
  "constraints": {
    "performance": ["string"],
    "security": ["string"],
    "scalability": ["string"]
  }
}
```

### Example Request

```json
{
  "project_id": "a1b2c3d4-e5f6-7890-abcd-ef1234567890",
  "project_name": "E-Commerce Platform",
  "project_description": "A modern e-commerce platform with microservices architecture",
  "tech_stack": {
    "framework": "NestJS",
    "language": "TypeScript",
    "database": "PostgreSQL",
    "orm": "Prisma",
    "authentication": "JWT",
    "api_style": "REST"
  },
  "file_structure": {
    "base_path": "backend/",
    "naming_conventions": [
      "Use kebab-case for file names",
      "Use PascalCase for class names"
    ],
    "folder_structure": [
      "backend/src/modules/",
      "backend/src/common/",
      "backend/src/config/"
    ]
  },
  "architectural_patterns": [
    "Microservices",
    "CQRS",
    "Event-Driven"
  ],
  "constraints": {
    "performance": ["Response time < 200ms"],
    "security": ["OWASP Top 10 compliance"],
    "scalability": ["Support 10,000 concurrent users"]
  }
}
```

### Expected Response

```json
{
  "success": true,
  "message": "Project metadata received successfully",
  "project_id": "a1b2c3d4-e5f6-7890-abcd-ef1234567890"
}
```

### Database Schema Recommendation

```sql
CREATE TABLE projects (
  id UUID PRIMARY KEY,
  project_id UUID UNIQUE NOT NULL,
  project_name VARCHAR(255) NOT NULL,
  project_description TEXT,
  tech_stack JSONB,
  file_structure JSONB,
  architectural_patterns JSONB,
  constraints JSONB,
  created_at TIMESTAMP DEFAULT NOW(),
  updated_at TIMESTAMP DEFAULT NOW()
);
```

---

## Webhook 2: Epics

### Endpoint
```
POST /epics
```

### Description
Receives all business epics for the project in a single batch.

### Request Body Schema

```json
{
  "project_id": "string (UUID v4)",
  "epics": [
    {
      "epic_id": "string (EP-XXX format)",
      "title": "string",
      "description": "string",
      "business_value": "string",
      "acceptance_criteria": ["string"],
      "priority": "string (Critical|High|Medium|Low)",
      "estimated_story_points": "number",
      "dependencies": ["string (epic_id)"]
    }
  ],
  "metadata": {
    "total_epics": "number",
    "generated_at": "string (ISO 8601)"
  }
}
```

### Example Request

```json
{
  "project_id": "a1b2c3d4-e5f6-7890-abcd-ef1234567890",
  "epics": [
    {
      "epic_id": "EP-001",
      "title": "User Authentication System",
      "description": "Implement secure user authentication with JWT",
      "business_value": "Enable secure user access to the platform",
      "acceptance_criteria": [
        "Users can register with email and password",
        "Users can login and receive JWT token",
        "Users can logout and invalidate token"
      ],
      "priority": "Critical",
      "estimated_story_points": 21,
      "dependencies": []
    },
    {
      "epic_id": "EP-002",
      "title": "Product Catalog Management",
      "description": "CRUD operations for product catalog",
      "business_value": "Allow admins to manage product inventory",
      "acceptance_criteria": [
        "Admins can create products",
        "Admins can update product details",
        "Admins can delete products"
      ],
      "priority": "High",
      "estimated_story_points": 34,
      "dependencies": ["EP-001"]
    }
  ],
  "metadata": {
    "total_epics": 2,
    "generated_at": "2025-10-27T10:30:00Z"
  }
}
```

### Expected Response

```json
{
  "success": true,
  "message": "Epics received successfully",
  "epics_created": 2,
  "epic_ids": ["EP-001", "EP-002"]
}
```

### Database Schema Recommendation

```sql
CREATE TABLE epics (
  id SERIAL PRIMARY KEY,
  project_id UUID REFERENCES projects(project_id),
  epic_id VARCHAR(20) UNIQUE NOT NULL,
  title VARCHAR(255) NOT NULL,
  description TEXT,
  business_value TEXT,
  acceptance_criteria JSONB,
  priority VARCHAR(20),
  estimated_story_points INTEGER,
  dependencies JSONB,
  created_at TIMESTAMP DEFAULT NOW(),
  updated_at TIMESTAMP DEFAULT NOW()
);
```

---

## Webhook 3: User Stories

### Endpoint
```
POST /stories
```

### Description
Receives all user stories from all epics in a single batch. Stories are combined from multiple epic-specific files.

### Request Body Schema

```json
{
  "project_id": "string (UUID v4)",
  "user_stories": [
    {
      "story_id": "string (US-XXX format)",
      "epic_id": "string (EP-XXX format)",
      "title": "string",
      "user_story": "string (As a... I want... So that...)",
      "acceptance_criteria": ["string (Given-When-Then format)"],
      "story_points": "number",
      "priority": "string (Critical|High|Medium|Low)",
      "dependencies": ["string (story_id)"],
      "technical_notes": "string"
    }
  ]
}
```

### Example Request

```json
{
  "project_id": "a1b2c3d4-e5f6-7890-abcd-ef1234567890",
  "user_stories": [
    {
      "story_id": "US-001",
      "epic_id": "EP-001",
      "title": "User Registration",
      "user_story": "As a new user, I want to register with email and password, so that I can access the platform",
      "acceptance_criteria": [
        "Given I am on the registration page, When I enter valid email and password, Then my account is created",
        "Given I enter an existing email, When I submit the form, Then I see an error message"
      ],
      "story_points": 5,
      "priority": "Critical",
      "dependencies": [],
      "technical_notes": "Use bcrypt for password hashing, validate email format"
    }
  ]
}
```


### Example Request (Epic 1)

```json
{
  "project_id": "a1b2c3d4-e5f6-7890-abcd-ef1234567890",
  "epic_id": "EP-001",
  "tasks": [
    {
      "task_id": "TASK-001",
      "story_id": "US-001",
      "title": "Create User Model and Database Schema",
      "description": "Design and implement the User model with Prisma ORM",
      "implementation_steps": [
        "Define User schema in schema.prisma",
        "Add fields: id, email, password, createdAt, updatedAt",
        "Run prisma migrate dev",
        "Generate Prisma client"
      ],
      "files_to_modify": ["backend/prisma/schema.prisma"],
      "files_to_create": ["backend/prisma/migrations/xxx_create_users.sql"],
      "branch_name": "feature/user-auth-user-model",
      "status": "pending",
      "estimated_hours": 4,
      "priority": "Critical",
      "dependencies": [],
      "technical_notes": "Use UUID for id, ensure email is unique"
    }
  ]
}
```

### Expected Response

```json
{
  "success": true,
  "message": "Tasks for EP-001 received successfully",
  "tasks_created": 1,
  "task_ids": ["TASK-001"]
}
```

### Database Schema Recommendation

```sql
CREATE TABLE technical_tasks (
  id SERIAL PRIMARY KEY,
  project_id UUID REFERENCES projects(project_id),
  epic_id VARCHAR(20) REFERENCES epics(epic_id),
  story_id VARCHAR(20) REFERENCES user_stories(story_id),
  task_id VARCHAR(20) UNIQUE NOT NULL,
  title VARCHAR(255) NOT NULL,
  description TEXT,
  implementation_steps JSONB,
  files_to_modify JSONB,
  files_to_create JSONB,
  branch_name VARCHAR(255),
  status VARCHAR(20) DEFAULT 'pending' CHECK (status IN ('pending', 'in_progress', 'completed', 'blocked', 'cancelled')),
  estimated_hours DECIMAL(5,2),
  priority VARCHAR(20),
  dependencies JSONB,
  technical_notes TEXT,
  created_at TIMESTAMP DEFAULT NOW(),
  updated_at TIMESTAMP DEFAULT NOW()
);
```

---

## Webhook 5: Test Cases

### Endpoint
```
POST /test-cases
```

### Description
Receives all test cases from all epics in a single batch. Test cases are combined from multiple epic-specific files.

### Request Body Schema

```json
{
  "project_id": "string (UUID v4)",
  "test_cases": [
    {
      "test_case_id": "string (TC-XXX format)",
      "task_id": "string (TASK-XXX format)",
      "story_id": "string (US-XXX format)",
      "epic_id": "string (EP-XXX format)",
      "test_type": "string (unit|integration|e2e)",
      "test_name": "string",
      "description": "string",
      "test_steps": ["string"],
      "expected_result": "string",
      "test_data": "object",
      "mocking_strategy": "string",
      "coverage_target": "number"
    }
  ]
}
```

### Example Request

```json
{
  "project_id": "a1b2c3d4-e5f6-7890-abcd-ef1234567890",
  "test_cases": [
    {
      "test_case_id": "TC-001",
      "task_id": "TASK-001",
      "story_id": "US-001",
      "epic_id": "EP-001",
      "test_type": "unit",
      "test_name": "Should create user with valid data",
      "description": "Test user creation with valid email and password",
      "test_steps": [
        "Create user with email 'test@example.com' and password 'Password123!'",
        "Verify user is created in database",
        "Verify password is hashed"
      ],
      "expected_result": "User created successfully with hashed password",
      "test_data": {
        "email": "test@example.com",
        "password": "Password123!"
      },
      "mocking_strategy": "Mock database connection",
      "coverage_target": 85
    }
  ]
}
```

### Expected Response

```json
{
  "success": true,
  "message": "Test cases received successfully",
  "test_cases_created": 1,
  "test_case_ids": ["TC-001"]
}
```

### Database Schema Recommendation

```sql
CREATE TABLE test_cases (
  id SERIAL PRIMARY KEY,
  project_id UUID REFERENCES projects(project_id),
  epic_id VARCHAR(20) REFERENCES epics(epic_id),
  story_id VARCHAR(20) REFERENCES user_stories(story_id),
  task_id VARCHAR(20) REFERENCES technical_tasks(task_id),
  test_case_id VARCHAR(20) UNIQUE NOT NULL,
  test_type VARCHAR(20),
  test_name VARCHAR(255) NOT NULL,
  description TEXT,
  test_steps JSONB,
  expected_result TEXT,
  test_data JSONB,
  mocking_strategy TEXT,
  coverage_target INTEGER,
  created_at TIMESTAMP DEFAULT NOW(),
  updated_at TIMESTAMP DEFAULT NOW()
);
```

---

## ID Mapping and Relationships

### ID Hierarchy

```
project_id (UUID v4)
  └── epic_id (EP-XXX)
      └── story_id (US-XXX)
          └── task_id (TASK-XXX)
              └── test_case_id (TC-XXX)
```

### ID Format Specifications

- **project_id**: UUID v4 format (e.g., `a1b2c3d4-e5f6-7890-abcd-ef1234567890`)
- **epic_id**: `EP-` prefix + 3-digit number (e.g., `EP-001`, `EP-002`)
- **story_id**: `US-` prefix + 3-digit number (e.g., `US-001`, `US-002`)
- **task_id**: `TASK-` prefix + 3-digit number (e.g., `TASK-001`, `TASK-002`)
- **test_case_id**: `TC-` prefix + 3-digit number (e.g., `TC-001`, `TC-002`)

### Validation Rules

1. **project_id** must be consistent across ALL webhooks
2. **epic_id** in stories must reference an existing epic
3. **story_id** in tasks must reference an existing story
4. **task_id** in test cases must reference an existing task
5. All IDs must be unique within their type

---

## Webhook Call Sequence

The webhooks are called in this specific order:

```
1. POST /project          (Once per project)
   ↓
2. POST /epics            (Once - all epics in batch)
   ↓
3. POST /stories          (Once - all stories in batch)
   ↓
4. POST /tasks            (Multiple times - one call per epic, sequential)
   ↓
5. POST /test-cases       (Once - all test cases in batch)
```

### Why Sequential for Tasks?

Tasks are sent **one epic at a time** (sequentially) to:
- Prevent overwhelming the webhook endpoint
- Allow for better error handling per epic
- Enable progress tracking per epic
- Reduce payload size per request

---

## Error Handling

### Error Response Format

```json
{
  "success": false,
  "error": {
    "code": "string",
    "message": "string",
    "details": "object"
  }
}
```

### Common Error Codes

- `INVALID_PROJECT_ID` - Project ID is missing or invalid format
- `DUPLICATE_ID` - ID already exists in database
- `MISSING_REFERENCE` - Referenced ID (epic_id, story_id, etc.) not found
- `SCHEMA_VALIDATION_ERROR` - Request body doesn't match expected schema
- `DATABASE_ERROR` - Database operation failed

### Retry Strategy

The CRM Integration Agent will retry failed requests with exponential backoff:
- 1st retry: Wait 2 seconds
- 2nd retry: Wait 4 seconds
- 3rd retry: Wait 8 seconds
- After 3 failures: Report error and stop

---

## Testing Your Webhooks

### 1. Start Your Webhook Server

```bash
# Example with Express.js
npm start
# Server should be running on http://localhost:3001
```

### 2. Test Individual Endpoints

Use curl or Postman to test each endpoint:

```bash
# Test Project Metadata
curl -X POST http://localhost:3001/api/webhook/project \
  -H "Content-Type: application/json" \
  -d '{"project_id":"test-123","project_name":"Test Project",...}'

# Test Epics
curl -X POST http://localhost:3001/api/webhook/epics \
  -H "Content-Type: application/json" \
  -d '{"project_id":"test-123","epics":[...]}'
```

### 3. Run Full Integration

Run the Task Generation System and monitor webhook calls:

```bash
# Monitor your webhook server logs
tail -f logs/webhook.log
```

---

## Security Considerations

### 1. Authentication

Add authentication to your webhooks:

```javascript
// Example: API Key authentication
app.use('/api/webhook', (req, res, next) => {
  const apiKey = req.headers['x-api-key'];
  if (apiKey !== process.env.WEBHOOK_API_KEY) {
    return res.status(401).json({ error: 'Unauthorized' });
  }
  next();
});
```

### 2. Rate Limiting

Implement rate limiting to prevent abuse:

```javascript
const rateLimit = require('express-rate-limit');

const limiter = rateLimit({
  windowMs: 15 * 60 * 1000, // 15 minutes
  max: 100 // limit each IP to 100 requests per windowMs
});

app.use('/api/webhook', limiter);
```

### 3. Input Validation

Always validate incoming data:

```javascript
const { body, validationResult } = require('express-validator');

app.post('/api/webhook/project',
  body('project_id').isUUID(),
  body('project_name').isString().notEmpty(),
  (req, res) => {
    const errors = validationResult(req);
    if (!errors.isEmpty()) {
      return res.status(400).json({ errors: errors.array() });
    }
    // Process request
  }
);
```

---

## Support

For questions or issues with webhook integration:
- Check the CRM Integration Agent logs
- Review the `crm-integration-report.json` file
- Verify your webhook server is running and accessible
- Check database constraints and foreign key relationships

### Expected Response

```json
{
  "success": true,
  "message": "User stories received successfully",
  "stories_created": 1,
  "story_ids": ["US-001"]
}
```

### Database Schema Recommendation

```sql
CREATE TABLE user_stories (
  id SERIAL PRIMARY KEY,
  project_id UUID REFERENCES projects(project_id),
  epic_id VARCHAR(20) REFERENCES epics(epic_id),
  story_id VARCHAR(20) UNIQUE NOT NULL,
  title VARCHAR(255) NOT NULL,
  user_story TEXT,
  acceptance_criteria JSONB,
  story_points INTEGER,
  priority VARCHAR(20),
  dependencies JSONB,
  technical_notes TEXT,
  created_at TIMESTAMP DEFAULT NOW(),
  updated_at TIMESTAMP DEFAULT NOW()
);
```

---

## Webhook 4: Technical Tasks

### Endpoint
```
POST /tasks
```

### Description
Receives technical tasks **one epic at a time** (sequential). This webhook is called multiple times, once for each epic.

### Request Body Schema

```json
{
  "project_id": "string (UUID v4)",
  "epic_id": "string (EP-XXX format)",
  "tasks": [
    {
      "task_id": "string (TASK-XXX format)",
      "story_id": "string (US-XXX format)",
      "title": "string",
      "description": "string",
      "implementation_steps": ["string"],
      "files_to_modify": ["string"],
      "files_to_create": ["string"],
      "branch_name": "string",
      "status": "string (pending|in_progress|completed|blocked|cancelled)",
      "estimated_hours": "number",
      "priority": "string (Critical|High|Medium|Low)",
      "dependencies": ["string (task_id)"],
      "technical_notes": "string"
    }
  ]
}
```


