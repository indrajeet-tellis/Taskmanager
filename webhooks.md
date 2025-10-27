# Webhook API Documentation

This document provides comprehensive instructions for AI agents and external systems to send data to the CRM webhook endpoints.

## Overview

The CRM system provides 5 webhook endpoints for receiving AI-generated project management data. Each endpoint accepts structured JSON data and automatically maps it to the appropriate database entities.

## Base URL

All webhook endpoints are available at:
```
http://localhost:3001/api/webhook/{endpoint}
```


## Webhook Endpoints

### 1. Project Summary Data

**Endpoint**: `POST /api/webhook/projects`

**Purpose**: Create or update project information with quality assessment and execution planning.

**Request Body**:
```json
{
  "project_summary": {
    "project_name": "Salon Management System",
    "project_description": "A comprehensive salon management platform",
    "overall_quality_score": 85,
    "quality_status": "PRODUCTION_READY",
    "total_phases": 5,
    "phase_status": "COMPLETED"
  },
  "execution_plan": {
    "total_tasks": 15,
    "total_estimated_hours": 120,
    "critical_path_duration": 20,
    "parallel_execution_opportunity": 35,
    "speedup_factor": 2.1,
    "recommended_team_size": 4,
    "skill_requirements": {
      "senior_developers": 2,
      "specialist": 1,
      "mid_level_developers": 1
    }
  },
  "key_findings": {
    "architecture_status": "Multi-tenant architecture with proper data isolation",
    "complexity_profile": "12 out of 15 tasks are HIGH complexity",
    "security_posture": "Comprehensive security measures including JWT auth and RBAC",
    "performance_targets": "API response times < 200ms, 500+ RPS capability"
  }
}
```

**Response**:
```json
{
  "success": true,
  "message": "Project created successfully",
  "project": {
    "id": "cmh7iw85z0001w7hrjhpm724q",
    "name": "Salon Management System",
    "qualityScore": 85,
    "totalEstimatedHours": 120,
    "status": "ACTIVE"
  }
}
```

### 2. Business Epics

**Endpoint**: `POST /api/webhook/epics`

**Purpose**: Create or update business epics with acceptance criteria and success metrics.

**Request Headers**:
- `x-project-id`: Required - Project ID from projects endpoint

**Request Body**:
```json
{
  "project_id": "cmh7iw85z0001w7hrjhpm724q",
  "epics": [
    {
      "epic_id": "EP-001",
      "title": "User Authentication & Authorization",
      "description": "Implement comprehensive user authentication and authorization system",
      "business_value": "Essential for security and user management",
      "user_personas": [
        "Salon Owner",
        "Staff Member",
        "System Administrator"
      ],
      "acceptance_criteria": [
        "Users can register and login securely",
        "Role-based access control implemented",
        "Session management working",
        "Password reset functionality available"
      ],
      "estimated_complexity": "L",
      "priority": "critical",
      "dependencies": [],
      "success_metrics": [
        "Login success rate > 95%",
        "Zero security vulnerabilities",
        "Authentication response time < 200ms"
      ]
    },
    {
      "epic_id": "EP-002",
      "title": "Appointment Management",
      "description": "Core appointment scheduling and management functionality",
      "business_value": "Core business functionality for salon operations",
      "user_personas": ["Salon Owner", "Staff Member", "Customer"],
      "acceptance_criteria": [
        "Staff can create and manage appointments",
        "Customers can book appointments online",
        "Calendar integration working",
        "Automated reminders configured"
      ],
      "estimated_complexity": "M",
      "priority": "high",
      "dependencies": ["EP-001"],
      "success_metrics": [
        "Appointment booking success rate > 90%",
        "No double-booking conflicts",
        "Reminder delivery rate > 85%"
      ]
    }
  ]
}
```

**Response**:
```json
{
  "success": true,
  "message": "Processed 2 epics with 0 errors",
  "results": [
    {
      "id": "cmh7ixz7s0003w7hrke72so8h",
      "epicId": "EP-001",
      "title": "User Authentication & Authorization",
      "action": "created"
    },
    {
      "id": "cmh7j456l0005w7hrty1q2wx",
      "epicId": "EP-002",
      "title": "Appointment Management",
      "action": "created"
    }
  ],
  "errors": [],
  "summary": {
    "total": 2,
    "created": 2,
    "updated": 0,
    "failed": 0
  }
}
```

### 3. User Stories

**Endpoint**: `POST /api/webhook/user-stories`

**Purpose**: Create or update INVEST-compliant user stories linked to epics.

**Request Headers**:
- `x-project-id`: Required - Project ID from projects endpoint

**Request Body**:
```json
{
  "project_id": "cmh7iw85z0001w7hrjhpm724q",
  "user_stories": [
    {
      "story_id": "US-001",
      "epic_id": "EP-001",
      "title": "Secure User Registration",
      "description": "As a new salon owner, I want to register my account securely so that I can start using the system",
      "persona": "Salon Owner",
      "acceptance_criteria": [
        {
          "scenario": "Successful registration",
          "given": "I am on the registration page",
          "when": "I enter valid email and password",
          "then": "My account is created and I'm redirected to setup"
        },
        {
          "scenario": "Email validation",
          "given": "I enter an invalid email",
          "when": "I submit the form",
          "then": "I see an error message about invalid email format"
        }
      ],
      "technical_notes": {
        "considerations": [
          "Email validation and verification",
          "Password strength requirements",
          "Account activation flow"
        ],
        "dependencies": [],
        "performance_notes": "Registration process < 3 seconds",
        "security_notes": "Email verification required, password hashing"
      },
      "story_points": 5,
      "estimated_hours": 8,
      "priority": "MUST",
      "invest_validation": {
        "independent": true,
        "negotiable": false,
        "valuable": true,
        "estimable": true,
        "small": true,
        "testable": true
      },
      "definition_of_done": [
        "Registration endpoint implemented",
        "Email verification working",
        "Password hashing secure",
        "All tests passing"
      ]
    },
    {
      "story_id": "US-002",
      "epic_id": "EP-002",
      "title": "Appointment Booking",
      "description": "As a customer, I want to book appointments online so that I can secure my preferred time slot",
      "persona": "Customer",
      "acceptance_criteria": [
        {
          "scenario": "Successful booking",
          "given": "I am viewing available appointments",
          "when": "I select a time slot and service",
          "then": "My appointment is confirmed and I receive confirmation"
        }
      ],
      "story_points": 3,
      "estimated_hours": 6,
      "priority": "SHOULD"
    }
  ]
}
```

**Response**:
```json
{
  "success": true,
  "message": "Processed 2 user stories with 0 errors",
  "results": [
    {
      "id": "cmh7iy6kw0005w7hrazoq21uy",
      "storyId": "US-001",
      "title": "Secure User Registration",
      "action": "created"
    },
    {
      "id": "cmh7j789m0007w7hr8b1n2x4",
      "storyId": "US-002",
      "title": "Appointment Booking",
      "action": "created"
    }
  ],
  "errors": [],
  "summary": {
    "total": 2,
    "created": 2,
    "updated": 0,
    "failed": 0
  }
}
```

### 4. Technical Tasks

**Endpoint**: `POST /api/webhook/technical-tasks`

**Purpose**: Create or update implementation tasks with detailed technical specifications.

**Request Headers**:
- `x-project-id`: Required - Project ID from projects endpoint

**Request Body**:
```json
{
  "project_id": "cmh7iw85z0001w7hrjhpm724q",
  "tasks": [
    {
      "task_id": "TASK-001",
      "story_id": "US-001",
      "epic_id": "EP-001",
      "title": "Implement User Registration API Endpoint",
      "description": "Create REST API endpoint for user registration with validation and email verification",
      "branch_name": "feature/user-registration",
      "acceptance_criteria": [
        "POST /api/auth/register endpoint created",
        "Email validation implemented",
        "Password hashing with bcrypt working",
        "Email verification email sent",
        "Proper error responses for invalid data"
      ],
      "implementation_steps": [
        "Create src/controllers/auth.controller.ts",
        "Add user registration service",
        "Implement email verification service",
        "Create registration validation schemas",
        "Add error handling and logging"
      ],
      "files_to_create": [
        {
          "path": "src/controllers/auth.controller.ts",
          "action": "create",
          "description": "Authentication controller with registration logic"
        },
        {
          "path": "src/services/auth/registration.service.ts",
          "action": "create",
          "description": "User registration business logic"
        }
      ],
      "files_to_modify": [
        {
          "path": "src/routes/auth.routes.ts",
          "action": "modify",
          "description": "Add registration endpoint"
        }
      ],
      "api_contracts": [
        {
          "endpoint": "POST /api/auth/register",
          "request_body": {
            "type": "object",
            "required": ["email", "password", "name"],
            "properties": {
              "email": { "type": "string", "format": "email" },
              "password": { "type": "string", "minLength": 8 },
              "name": { "type": "string", "minLength": 2 }
            }
          },
          "response_success": {
            "status": 201,
            "body": {
              "type": "object",
              "properties": {
                "success": true,
                "data": {
                  "user": { "id": "string", "email": "string", "name": "string" },
                  "message": "Registration successful. Please verify your email."
                }
              }
            }
          }
        }
      ],
      "estimated_hours": 6,
      "complexity": "MEDIUM",
      "technical_notes": {
        "patterns": "Controller-Service pattern, REST API design",
        "considerations": [
          "Rate limiting for registration",
          "Email template design",
          "Error message localization"
        ],
        "security_notes": "Input validation, password hashing, email verification",
        "performance_notes": "Registration response < 2 seconds, email sending async"
      }
    },
    {
      "task_id": "TASK-002",
      "story_id": "US-002",
      "epic_id": "EP-002",
      "title": "Create Appointment Booking Service",
      "description": "Implement service layer for appointment booking with validation and conflict detection",
      "branch_name": "feature/appointment-booking",
      "acceptance_criteria": [
        "Appointment booking service created",
        "Time slot validation working",
        "Conflict detection implemented",
        "Calendar integration functional"
      ],
      "estimated_hours": 8,
      "complexity": "MEDIUM"
    }
  ]
}
```

**Response**:
```json
{
  "success": true,
  "message": "Processed 2 technical tasks with 0 errors",
  "results": [
    {
      "id": "cmh7j76m10007w7hro9u2374i",
      "taskId": "TASK-001",
      "title": "Implement User Registration API Endpoint",
      "action": "created"
    },
    {
      "id": "cmh7j890n0009w7hr5o6p1q2",
      "taskId": "TASK-002",
      "title": "Create Appointment Booking Service",
      "action": "created"
    }
  ],
  "errors": [],
  "summary": {
    "total": 2,
    "created": 2,
    "updated": 0,
    "failed": 0
  }
}
```

### 5. Test Cases

**Endpoint**: `POST /api/webhook/test-cases`

**Purpose**: Create or update test cases linked to technical tasks.

**Request Headers**:
- `x-project-id`: Required - Project ID from projects endpoint

**Request Body**:
```json
{
  "project_id": "cmh7iw85z0001w7hrjhpm724q",
  "test_cases": [
    {
      "test_id": "TC-001-001",
      "task_id": "TASK-001",
      "name": "User Registration - Valid Input",
      "description": "Test successful user registration with valid input data",
      "test_type": "unit",
      "framework": "Jest",
      "test_steps": [
        "Generate valid user data",
        "Send POST request to /api/auth/register",
        "Verify 201 status response",
        "Check user creation in database",
        "Verify email verification email sent"
      ],
      "expected_result": "User account created successfully with verification email sent",
      "edge_cases": [
        "Special characters in name",
        "Long email addresses",
        "Maximum length password"
      ],
      "mocking": [
        "Email service mock",
        "Database transaction mock"
      ]
    },
    {
      "test_id": "TC-001-002",
      "task_id": "TASK-001",
      "name": "User Registration - Duplicate Email",
      "description": "Test registration rejection for duplicate email addresses",
      "test_type": "unit",
      "framework": "Jest",
      "test_steps": [
        "Register user with email",
        "Attempt registration with same email",
        "Verify 409 conflict response"
      ],
      "expected_result": "Registration rejected with appropriate error message"
    },
    {
      "test_id": "TC-002-001",
      "task_id": "TASK-002",
      "name": "Appointment Booking - Time Slot Available",
      "description": "Test successful appointment booking for available time slot",
      "test_type": "integration",
      "framework": "Supertest",
      "test_steps": [
        "Create test salon and staff",
        "Check available time slots",
        "Book appointment for available slot",
        "Verify booking confirmation"
      ],
      "expected_result": "Appointment booked successfully with confirmation",
      "performance_requirements": [
        "Booking response time < 1 second",
        "Handle 100 concurrent bookings"
      ]
    }
  ]
}
```

**Response**:
```json
{
  "success": true,
  "message": "Processed 3 test cases with 0 errors",
  "results": [
    {
      "id": "cmh7j9r7g0009w7hrxb5dajil",
      "testId": "TC-001-001",
      "name": "User Registration - Valid Input",
      "action": "created"
    },
    {
      "id": "cmh7ja0b000bw7hrv51o1k8",
      "testId": "TC-001-002",
      "name": "User Registration - Duplicate Email",
      "action": "created"
    },
    {
      "id": "cmh7jb1c000dw7hrtz8j0m2",
      "testId": "TC-002-001",
      "name": "Appointment Booking - Time Slot Available",
      "action": "created"
    }
  ],
  "errors": [],
  "summary": {
    "total": 3,
    "created": 3,
    "updated": 0,
    "failed": 0
  }
}
```


## Data Relationships

The webhook endpoints automatically establish relationships between entities:

```
Project (1)
├── Epics (many)
│   └── User Stories (many)
│       └── Technical Tasks (many)
│           └── Test Cases (many)
```

- **Epics** are linked to Projects via `project_id`
- **User Stories** are linked to Epics via `epic_id` and Projects via `project_id`
- **Technical Tasks** are linked to User Stories via `story_id`, Epics via `epic_id`, and Projects via `project_id`
- **Test Cases** are linked to Technical Tasks via `task_id` and Projects via `project_id`

## Error Handling

All endpoints return consistent error responses:

### Validation Error (HTTP 400)
```json
{
  "error": "Missing required fields: project_summary, project_description"
}
```

### Authentication Error (HTTP 401)
```json
{
  "error": "Invalid API key"
}
```

### Not Found Error (HTTP 404)
```json
{
  "error": "Project with ID cmh7invalid not found"
}
```

### Database Error (HTTP 500)
```json
{
  "error": "Database operation failed: P2003"
}
```

## Best Practices

### For AI Agents

1. **Send in Sequence**: Always create projects first, then epics, then user stories, then tasks, then test cases
2. **Use Consistent IDs**: Maintain consistent epic_id, story_id, and task_id references
3. **Batch Operations**: Send multiple items in a single request when possible
4. **Handle Updates**: Use the same endpoint to update existing entities
5. **Validate Responses**: Check the success/failure counts in responses

### For API Consumers

1. **Retries**: Implement exponential backoff for HTTP 5xx errors
2. **Idempotency**: The same data sent multiple times will update rather than duplicate
3. **Signature Validation**: Implement HMAC signature validation if security is critical
4. **Rate Limiting**: Monitor rate limit headers and implement client-side throttling
5. **Error Recovery**: Log errors and implement appropriate retry strategies

## Testing Endpoints

For testing and validation, use these endpoints:

### Test Database Connection
```bash
curl -X GET http://localhost:3001/api/webhook/test-connection
```

### Create Test User
```bash
curl -X POST http://localhost:3001/api/webhook/test-user
```

## Example Integration Sequence

Here's a complete example of how an AI agent would send data:

```bash
# 1. Create project
PROJECT_RESPONSE=$(curl -s -X POST http://localhost:3001/api/webhook/projects \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer your-api-key" \
  -d '{
    "project_summary": {
      "project_name": "My Project",
      "project_description": "Project description",
      "overall_quality_score": 90
    }
  }')

PROJECT_ID=$(echo $PROJECT_RESPONSE | jq -r '.project.id')

# 2. Create epics
curl -s -X POST http://localhost:3001/api/webhook/epics \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer your-api-key" \
  -H "x-project-id: $PROJECT_ID" \
  -d '{
    "epics": [{
      "epic_id": "EP-001",
      "title": "My Epic",
      "description": "Epic description"
    }]
  }'

# 3. Continue with user stories, tasks, test cases...
```

## Support

For questions or issues with the webhook API:

- **Documentation**: Check this guide first
- **Testing**: Use the provided test endpoints
- **Error Logs**: Check server logs for detailed error information
- **API Key**: Contact your system administrator for API key management