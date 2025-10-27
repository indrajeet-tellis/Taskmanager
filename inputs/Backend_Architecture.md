# 🏗️ Salon Management SaaS — Backend Architecture Document

## 🎯 Architecture Overview

This document defines the backend architecture for the Salon Management SaaS platform. The architecture emphasizes scalability, reliability, security, and maintainability while supporting multi-tenant operations and high-volume transaction processing.

### Core Design Principles
- **Multi-Tenant First**: Complete data isolation and tenant-aware operations
- **Microservices Ready**: Modular architecture for future scaling
- **Security by Design**: Zero-trust security model with defense in depth
- **API-First**: Comprehensive RESTful API with documentation
- **Event-Driven**: Asynchronous processing for scalability
- **Cloud Native**: Leveraging cloud services for scalability and reliability

---

## 🛠️ Technology Stack

### Core Platform
- **Runtime**: Node.js 20+ LTS with TypeScript 5.0+
- **Framework**: Express.js 4.18+ with TypeScript
- **Package Manager**: pnpm for efficient dependency management
- **Process Manager**: PM2 for production process management

### Database & Storage
- **Primary Database**: PostgreSQL 15+ with JSONB support
- **Caching**: Redis 7.0+ cluster for session and data caching
- **File Storage**: AWS S3 for file storage and CDN
- **Search**: PostgreSQL Full-Text Search + Elasticsearch for advanced search
- **Backup**: Automated daily backups with point-in-time recovery

### Authentication & Security
- **Authentication**: JWT with refresh token mechanism
- **Authorization**: Role-Based Access Control (RBAC)
- **Encryption**: bcrypt for passwords, AES-256 for sensitive data
- **API Security**: Helmet.js, CORS, rate limiting
- **Secrets Management**: AWS Secrets Manager or HashiCorp Vault

### API & Communication
- **API Gateway**: Express.js with middleware architecture
- **Documentation**: OpenAPI 3.0 with Swagger UI
- **Validation**: Joi or Zod for request/response validation
- **Background Jobs**: Bull Queue with Redis
- **Real-time**: Socket.io for live updates
- **Message Queue**: Redis Pub/Sub + Bull Queue

### Development & Operations
- **Language**: TypeScript 5.0+ with strict mode
- **Testing**: Jest for unit/integration, Supertest for API testing
- **Code Quality**: ESLint + Prettier + Husky pre-commit hooks
- **Containerization**: Docker with multi-stage builds
- **CI/CD**: GitHub Actions with automated testing and deployment
- **Monitoring**: Prometheus + Grafana + Sentry

---

## 🏛️ System Architecture

### High-Level Architecture
```
┌─────────────────────────────────────────────────────────────┐
│                        CDN (CloudFront)                     │
├─────────────────────────────────────────────────────────────┤
│                    Load Balancer (ALB)                      │
├─────────────────────────────────────────────────────────────┤
│  Application Servers (EC2 Auto Scaling Group)               │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐           │
│  │   Server 1  │ │   Server 2  │ │   Server N  │           │
│  │             │ │             │ │             │           │
│  │   Express   │ │   Express   │ │   Express   │           │
│  │    APIs     │ │    APIs     │ │    APIs     │           │
│  └─────────────┘ └─────────────┘ └─────────────┘           │
├─────────────────────────────────────────────────────────────┤
│  Background Job Processors (EC2)                           │
│  ┌─────────────┐ ┌─────────────┐                           │
│  │   Queue 1   │ │   Queue 2   │                           │
│  │ Processor   │ │ Processor   │                           │
│  └─────────────┘ └─────────────┘                           │
├─────────────────────────────────────────────────────────────┤
│  Data Layer                                                  │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐           │
│  │ PostgreSQL  │ │   Redis     │ │   S3        │           │
│  │  Primary    │ │   Cache     │ │   Storage   │           │
│  │ + Replicas  │ │   Cluster   │ │   Files     │           │
│  └─────────────┘ └─────────────┘ └─────────────┘           │
├─────────────────────────────────────────────────────────────┤
│  External Services                                          │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐           │
│  │   Stripe    │ │   Twilio    │ │   SendGrid  │           │
│  │  Payments   │ │   SMS       │ │   Email     │           │
│  └─────────────┘ └─────────────┘ └─────────────┘           │
└─────────────────────────────────────────────────────────────┘
```

### Multi-Tenant Architecture
```
┌─────────────────────────────────────────────────────────────┐
│                    Multi-Tenant Router                      │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐           │
│  │  salon1.    │ │  salon2.    │ │  salonN.    │           │
│  │example.com  │ │example.com  │ │example.com  │           │
│  └─────────────┘ └─────────────┘ └─────────────┘           │
│           │               │               │                 │
│           └───────────────┼───────────────┘                 │
│                           │                                 │
│              ┌─────────────▼─────────────┐                 │
│              │     Application Layer      │                 │
│              │  (Tenant-Aware Services)   │                 │
│              └─────────────┬─────────────┘                 │
│                           │                                 │
│              ┌─────────────▼─────────────┐                 │
│              │       Data Layer          │                 │
│              │   (Tenant Isolation)      │                 │
│              └───────────────────────────┘                 │
└─────────────────────────────────────────────────────────────┘
```

---

## 📁 Project Structure

### Monorepo Structure
```
backend/
├── apps/                 # Application services
│   ├── api/             # Main API application
│   ├── worker/          # Background job processor
│   └── websocket/       # Real-time server
├── packages/            # Shared packages
│   ├── database/        # Database models and migrations
│   ├── auth/            # Authentication service
│   ├── common/          # Shared utilities and types
│   ├── notifications/   # Notification service
│   └── payments/        # Payment service
├── libs/                # External libraries
├── config/              # Configuration files
├── scripts/             # Deployment and utility scripts
├── tests/               # E2E and integration tests
└── docs/                # API documentation
```

### API Application Structure
```
apps/api/
├── src/
│   ├── controllers/         # Request handlers
│   │   ├── auth/           # Authentication controllers
│   │   ├── appointments/   # Appointment controllers
│   │   ├── clients/        # Client management
│   │   ├── staff/          # Staff management
│   │   ├── billing/        # Billing and payments
│   │   ├── inventory/      # Inventory management
│   │   ├── reports/        # Analytics and reports
│   │   └── admin/          # Admin panel
│   ├── services/           # Business logic services
│   ├── repositories/       # Data access layer
│   ├── middleware/         # Custom middleware
│   ├── routes/             # Route definitions
│   ├── validators/         # Request validation schemas
│   ├── utils/              # Utility functions
│   ├── types/              # TypeScript type definitions
│   ├── config/             # Application configuration
│   └── app.ts              # Application entry point
├── tests/                  # Test files
├── docs/                   # API documentation
└── package.json
```

---

## 🗄️ Database Architecture

### Database Schema Design

#### Core Tables
```sql
-- Tenants
CREATE TABLE tenants (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name VARCHAR(255) NOT NULL,
    subdomain VARCHAR(100) UNIQUE NOT NULL,
    plan_type VARCHAR(50) NOT NULL DEFAULT 'basic',
    settings JSONB DEFAULT '{}',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Users (Multi-tenant)
CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL REFERENCES tenants(id) ON DELETE CASCADE,
    email VARCHAR(255) NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    first_name VARCHAR(100) NOT NULL,
    last_name VARCHAR(100) NOT NULL,
    role VARCHAR(50) NOT NULL,
    phone VARCHAR(20),
    avatar_url TEXT,
    is_active BOOLEAN DEFAULT true,
    last_login_at TIMESTAMP WITH TIME ZONE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    UNIQUE(tenant_id, email)
);

-- Services
CREATE TABLE services (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL REFERENCES tenants(id) ON DELETE CASCADE,
    name VARCHAR(255) NOT NULL,
    description TEXT,
    duration_minutes INTEGER NOT NULL,
    price DECIMAL(10,2) NOT NULL,
    category VARCHAR(100),
    is_active BOOLEAN DEFAULT true,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Appointments
CREATE TABLE appointments (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id UUID NOT NULL REFERENCES tenants(id) ON DELETE CASCADE,
    client_id UUID NOT NULL REFERENCES users(id),
    staff_id UUID NOT NULL REFERENCES users(id),
    service_id UUID NOT NULL REFERENCES services(id),
    start_time TIMESTAMP WITH TIME ZONE NOT NULL,
    end_time TIMESTAMP WITH TIME ZONE NOT NULL,
    status VARCHAR(50) NOT NULL DEFAULT 'scheduled',
    notes TEXT,
    price DECIMAL(10,2),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Clients (Extended user profiles)
CREATE TABLE client_profiles (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    tenant_id UUID NOT NULL REFERENCES tenants(id) ON DELETE CASCADE,
    date_of_birth DATE,
    gender VARCHAR(20),
    address TEXT,
    city VARCHAR(100),
    state VARCHAR(100),
    postal_code VARCHAR(20),
    country VARCHAR(100),
    preferences JSONB DEFAULT '{}',
    loyalty_points INTEGER DEFAULT 0,
    notes TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    UNIQUE(user_id, tenant_id)
);
```

#### Database Indexes
```sql
-- Performance indexes
CREATE INDEX idx_users_tenant_email ON users(tenant_id, email);
CREATE INDEX idx_appointments_tenant_start ON appointments(tenant_id, start_time);
CREATE INDEX idx_appointments_staff_date ON appointments(staff_id, DATE(start_time));
CREATE INDEX idx_appointments_client_date ON appointments(client_id, DATE(start_time));
CREATE INDEX idx_services_tenant_active ON services(tenant_id, is_active) WHERE is_active = true;

-- Full-text search indexes
CREATE INDEX idx_users_search ON users USING gin(to_tsvector('english', first_name || ' ' || last_name || ' ' || email));
CREATE INDEX idx_services_search ON services USING gin(to_tsvector('english', name || ' ' || COALESCE(description, '')));

-- JSONB indexes for settings/preferences
CREATE INDEX idx_tenant_settings ON tenants USING gin(settings);
CREATE INDEX idx_client_preferences ON client_profiles USING gin(preferences);
```

### Database Connection & Pooling
```typescript
// database/connection.ts
import { Pool, PoolConfig } from 'pg';
import { logger } from '../utils/logger';

const config: PoolConfig = {
  host: process.env.DB_HOST,
  port: parseInt(process.env.DB_PORT || '5432'),
  database: process.env.DB_NAME,
  user: process.env.DB_USER,
  password: process.env.DB_PASSWORD,
  max: 20, // Maximum number of connections
  idleTimeoutMillis: 30000,
  connectionTimeoutMillis: 2000,
  ssl: process.env.NODE_ENV === 'production' ? { rejectUnauthorized: false } : false,
};

export const pool = new Pool(config);

// Connection pool monitoring
pool.on('connect', () => {
  logger.info('New database connection established');
});

pool.on('error', (err) => {
  logger.error('Database connection error:', err);
});

// Health check
export const checkDatabaseHealth = async (): Promise<boolean> => {
  try {
    const result = await pool.query('SELECT 1');
    return result.rows.length > 0;
  } catch (error) {
    logger.error('Database health check failed:', error);
    return false;
  }
};
```

---

## 🔐 Authentication & Authorization

### JWT Implementation
```typescript
// services/auth.service.ts
import jwt from 'jsonwebtoken';
import bcrypt from 'bcrypt';
import { config } from '../config';

export interface JWTPayload {
  userId: string;
  tenantId: string;
  email: string;
  role: string;
  permissions: string[];
}

export class AuthService {
  private readonly accessTokenExpiry = '15m';
  private readonly refreshTokenExpiry = '7d';

  async hashPassword(password: string): Promise<string> {
    return bcrypt.hash(password, 12);
  }

  async verifyPassword(password: string, hash: string): Promise<boolean> {
    return bcrypt.compare(password, hash);
  }

  generateAccessToken(payload: Omit<JWTPayload, 'exp' | 'iat'>): string {
    return jwt.sign(payload, config.jwt.secret, {
      expiresIn: this.accessTokenExpiry,
      issuer: 'salon-saas',
      audience: payload.tenantId,
    });
  }

  generateRefreshToken(payload: Pick<JWTPayload, 'userId' | 'tenantId'>): string {
    return jwt.sign(payload, config.jwt.refreshSecret, {
      expiresIn: this.refreshTokenExpiry,
      issuer: 'salon-saas',
    });
  }

  verifyAccessToken(token: string): JWTPayload {
    try {
      return jwt.verify(token, config.jwt.secret) as JWTPayload;
    } catch (error) {
      throw new Error('Invalid access token');
    }
  }

  verifyRefreshToken(token: string): Pick<JWTPayload, 'userId' | 'tenantId'> {
    try {
      return jwt.verify(token, config.jwt.refreshSecret) as Pick<JWTPayload, 'userId' | 'tenantId'>;
    } catch (error) {
      throw new Error('Invalid refresh token');
    }
  }
}
```

### Authorization Middleware
```typescript
// middleware/auth.middleware.ts
import { Request, Response, NextFunction } from 'express';
import { AuthService } from '../services/auth.service';

export interface AuthenticatedRequest extends Request {
  user?: {
    userId: string;
    tenantId: string;
    email: string;
    role: string;
    permissions: string[];
  };
}

export const authenticate = async (
  req: AuthenticatedRequest,
  res: Response,
  next: NextFunction
): Promise<void> => {
  try {
    const authHeader = req.headers.authorization;

    if (!authHeader?.startsWith('Bearer ')) {
      res.status(401).json({ error: 'Missing or invalid authorization header' });
      return;
    }

    const token = authHeader.substring(7);
    const authService = new AuthService();
    const payload = authService.verifyAccessToken(token);

    // Add user info to request
    req.user = payload;

    // Add tenant context to request
    req.headers['x-tenant-id'] = payload.tenantId;

    next();
  } catch (error) {
    res.status(401).json({ error: 'Invalid or expired token' });
  }
};

export const authorize = (requiredPermissions: string[]) => {
  return (req: AuthenticatedRequest, res: Response, next: NextFunction): void => {
    if (!req.user) {
      res.status(401).json({ error: 'Authentication required' });
      return;
    }

    const hasPermission = requiredPermissions.every(permission =>
      req.user!.permissions.includes(permission)
    );

    if (!hasPermission) {
      res.status(403).json({ error: 'Insufficient permissions' });
      return;
    }

    next();
  };
};

export const requireRole = (roles: string | string[]) => {
  const allowedRoles = Array.isArray(roles) ? roles : [roles];

  return (req: AuthenticatedRequest, res: Response, next: NextFunction): void => {
    if (!req.user || !allowedRoles.includes(req.user.role)) {
      res.status(403).json({ error: 'Insufficient role permissions' });
      return;
    }
    next();
  };
};
```

---

## 🌐 API Architecture

### API Gateway Structure
```typescript
// app.ts
import express from 'express';
import cors from 'cors';
import helmet from 'helmet';
import compression from 'compression';
import rateLimit from 'express-rate-limit';
import { tenantMiddleware } from './middleware/tenant.middleware';
import { errorHandler } from './middleware/error.middleware';
import { requestLogger } from './middleware/logging.middleware';
import { authRoutes } from './routes/auth.routes';
import { appointmentRoutes } from './routes/appointment.routes';
import { clientRoutes } from './routes/client.routes';
// ... other routes

const app = express();

// Security middleware
app.use(helmet());
app.use(cors({
  origin: process.env.ALLOWED_ORIGINS?.split(',') || ['http://localhost:3000'],
  credentials: true,
}));

// Rate limiting
const limiter = rateLimit({
  windowMs: 15 * 60 * 1000, // 15 minutes
  max: 100, // limit each IP to 100 requests per windowMs
  message: 'Too many requests from this IP, please try again later.',
});
app.use('/api', limiter);

// Body parsing
app.use(express.json({ limit: '10mb' }));
app.use(express.urlencoded({ extended: true, limit: '10mb' }));

// Compression
app.use(compression());

// Request logging
app.use(requestLogger);

// Tenant middleware (for multi-tenancy)
app.use(tenantMiddleware);

// Health check
app.get('/health', (req, res) => {
  res.json({ status: 'ok', timestamp: new Date().toISOString() });
});

// API routes
app.use('/api/auth', authRoutes);
app.use('/api/appointments', appointmentRoutes);
app.use('/api/clients', clientRoutes);
app.use('/api/staff', staffRoutes);
app.use('/api/services', serviceRoutes);
app.use('/api/billing', billingRoutes);
app.use('/api/inventory', inventoryRoutes);
app.use('/api/reports', reportRoutes);
app.use('/api/admin', adminRoutes);

// Error handling
app.use(errorHandler);

export default app;
```

### Route Structure
```typescript
// routes/appointment.routes.ts
import { Router } from 'express';
import { authenticate, authorize } from '../middleware/auth.middleware';
import { AppointmentController } from '../controllers/appointment.controller';
import { appointmentValidator } from '../validators/appointment.validator';

const router = Router();
const appointmentController = new AppointmentController();

// All appointment routes require authentication
router.use(authenticate);

// GET /api/appointments - List appointments
router.get('/',
  authorize(['appointments:read']),
  appointmentValidator.listAppointments,
  appointmentController.listAppointments
);

// POST /api/appointments - Create appointment
router.post('/',
  authorize(['appointments:create']),
  appointmentValidator.createAppointment,
  appointmentController.createAppointment
);

// GET /api/appointments/:id - Get appointment details
router.get('/:id',
  authorize(['appointments:read']),
  appointmentValidator.getAppointment,
  appointmentController.getAppointment
);

// PUT /api/appointments/:id - Update appointment
router.put('/:id',
  authorize(['appointments:update']),
  appointmentValidator.updateAppointment,
  appointmentController.updateAppointment
);

// DELETE /api/appointments/:id - Cancel appointment
router.delete('/:id',
  authorize(['appointments:delete']),
  appointmentValidator.cancelAppointment,
  appointmentController.cancelAppointment
);

export default router;
```

### Validation Schema
```typescript
// validators/appointment.validator.ts
import Joi from 'joi';
import { Request, Response, NextFunction } from 'express';

export const appointmentValidator = {
  createAppointment: (req: Request, res: Response, next: NextFunction) => {
    const schema = Joi.object({
      clientId: Joi.string().uuid().required(),
      staffId: Joi.string().uuid().required(),
      serviceId: Joi.string().uuid().required(),
      startTime: Joi.date().iso().required(),
      notes: Joi.string().max(1000).optional(),
    });

    const { error } = schema.validate(req.body);
    if (error) {
      return res.status(400).json({
        error: 'Validation failed',
        details: error.details.map(detail => detail.message),
      });
    }
    next();
  },

  updateAppointment: (req: Request, res: Response, next: NextFunction) => {
    const schema = Joi.object({
      startTime: Joi.date().iso().optional(),
      notes: Joi.string().max(1000).optional(),
      status: Joi.string().valid('scheduled', 'completed', 'cancelled', 'no-show').optional(),
    });

    const { error } = schema.validate(req.body);
    if (error) {
      return res.status(400).json({
        error: 'Validation failed',
        details: error.details.map(detail => detail.message),
      });
    }
    next();
  },

  listAppointments: (req: Request, res: Response, next: NextFunction) => {
    const schema = Joi.object({
      page: Joi.number().integer().min(1).default(1),
      limit: Joi.number().integer().min(1).max(100).default(20),
      startDate: Joi.date().iso().optional(),
      endDate: Joi.date().iso().optional(),
      staffId: Joi.string().uuid().optional(),
      clientId: Joi.string().uuid().optional(),
      status: Joi.string().valid('scheduled', 'completed', 'cancelled', 'no-show').optional(),
    });

    const { error, value } = schema.validate(req.query);
    if (error) {
      return res.status(400).json({
        error: 'Validation failed',
        details: error.details.map(detail => detail.message),
      });
    }
    req.query = value;
    next();
  },
};
```

---

## 🔄 Background Job Processing

### Queue Configuration
```typescript
// queues/queue.config.ts
import Bull from 'bull';
import Redis from 'ioredis';
import { config } from '../config';

// Redis connection for queues
const redisConfig = {
  host: config.redis.host,
  port: config.redis.port,
  password: config.redis.password,
  maxRetriesPerRequest: 3,
  retryDelayOnFailover: 100,
};

export const appointmentQueue = new Bull('appointment processing', {
  redis: redisConfig,
  defaultJobOptions: {
    removeOnComplete: 100,
    removeOnFail: 50,
    attempts: 3,
    backoff: {
      type: 'exponential',
      delay: 2000,
    },
  },
});

export const notificationQueue = new Bull('notification processing', {
  redis: redisConfig,
  defaultJobOptions: {
    removeOnComplete: 100,
    removeOnFail: 50,
    attempts: 5,
    backoff: {
      type: 'exponential',
      delay: 5000,
    },
  },
});

export const reportQueue = new Bull('report generation', {
  redis: redisConfig,
  defaultJobOptions: {
    removeOnComplete: 50,
    removeOnFail: 10,
    attempts: 2,
    backoff: {
      type: 'fixed',
      delay: 10000,
    },
  },
});
```

### Job Processors
```typescript
// processors/appointment.processor.ts
import { Process, Processor } from '@bull bull';
import { AppointmentService } from '../services/appointment.service';
import { NotificationService } from '../services/notification.service';
import { logger } from '../utils/logger';

@Processor('appointment processing')
export class AppointmentProcessor {
  private appointmentService = new AppointmentService();
  private notificationService = new NotificationService();

  @Process('send-reminder')
  async sendAppointmentReminder(job: { data: { appointmentId: string } }) {
    try {
      const { appointmentId } = job.data;
      const appointment = await this.appointmentService.getAppointmentById(appointmentId);

      if (appointment.status !== 'scheduled') {
        logger.info(`Skipping reminder for appointment ${appointmentId} - status is ${appointment.status}`);
        return;
      }

      await this.notificationService.sendAppointmentReminder(appointment);
      logger.info(`Reminder sent for appointment ${appointmentId}`);
    } catch (error) {
      logger.error(`Failed to send reminder for appointment ${job.data.appointmentId}:`, error);
      throw error;
    }
  }

  @Process('process-cancellation')
  async processCancellation(job: { data: { appointmentId: string; reason: string } }) {
    try {
      const { appointmentId, reason } = job.data;
      const appointment = await this.appointmentService.getAppointmentById(appointmentId);

      // Update appointment status
      await this.appointmentService.updateAppointmentStatus(appointmentId, 'cancelled');

      // Send notifications
      await this.notificationService.sendCancellationNotification(appointment, reason);

      // Process refund if applicable
      if (appointment.paymentId) {
        await this.appointmentService.processRefund(appointment.paymentId);
      }

      logger.info(`Cancellation processed for appointment ${appointmentId}`);
    } catch (error) {
      logger.error(`Failed to process cancellation for appointment ${job.data.appointmentId}:`, error);
      throw error;
    }
  }

  @Process('check-no-shows')
  async checkNoShows(job: { data: { date: string } }) {
    try {
      const { date } = job.data;
      const noShowAppointments = await this.appointmentService.getNoShowAppointments(date);

      for (const appointment of noShowAppointments) {
        await this.appointmentService.markAsNoShow(appointment.id);
        await this.notificationService.sendNoShowNotification(appointment);
      }

      logger.info(`Processed ${noShowAppointments.length} no-show appointments for ${date}`);
    } catch (error) {
      logger.error(`Failed to check no-shows for ${job.data.date}:`, error);
      throw error;
    }
  }
}
```

### Job Scheduling
```typescript
// jobs/scheduler.ts
import { cron } from 'bull';
import { appointmentQueue } from '../queues/queue.config';
import { logger } from '../utils/logger';

export class JobScheduler {
  static setupScheduledJobs() {
    // Send appointment reminders (1 hour before)
    appointmentQueue.add(
      'send-reminders',
      {},
      {
        repeat: { cron: '0 * * * *' }, // Every hour
      }
    );

    // Check for no-shows (every 30 minutes)
    appointmentQueue.add(
      'check-no-shows',
      { date: new Date().toISOString().split('T')[0] },
      {
        repeat: { cron: '*/30 * * * *' }, // Every 30 minutes
      }
    );

    // Generate daily reports (at 2 AM)
    appointmentQueue.add(
      'generate-daily-reports',
      {},
      {
        repeat: { cron: '0 2 * * *' }, // Every day at 2 AM
      }
    );

    // Clean up old appointments (weekly on Sunday at 3 AM)
    appointmentQueue.add(
      'cleanup-old-appointments',
      {},
      {
        repeat: { cron: '0 3 * * 0' }, // Sunday at 3 AM
      }
    );

    logger.info('Scheduled jobs configured successfully');
  }
}
```

---

## 📊 Real-time Communication

### WebSocket Server
```typescript
// websocket/server.ts
import { Server as SocketIOServer } from 'socket.io';
import { Server as HTTPServer } from 'http';
import { authenticateSocket } from './middleware/auth.middleware';
import { logger } from '../utils/logger';

export class WebSocketServer {
  private io: SocketIOServer;

  constructor(httpServer: HTTPServer) {
    this.io = new SocketIOServer(httpServer, {
      cors: {
        origin: process.env.ALLOWED_ORIGINS?.split(',') || ['http://localhost:3000'],
        methods: ['GET', 'POST'],
      },
      transports: ['websocket', 'polling'],
    });

    this.setupMiddleware();
    this.setupEventHandlers();
  }

  private setupMiddleware() {
    // Authentication middleware
    this.io.use(authenticateSocket);
  }

  private setupEventHandlers() {
    this.io.on('connection', (socket) => {
      const { user } = socket.handshake.auth;
      logger.info(`User ${user.userId} connected from tenant ${user.tenantId}`);

      // Join tenant room
      socket.join(`tenant:${user.tenantId}`);

      // Join user-specific room
      socket.join(`user:${user.userId}`);

      // Handle appointment updates
      socket.on('appointment:update', async (data) => {
        try {
          // Broadcast to tenant room
          this.io.to(`tenant:${user.tenantId}`).emit('appointment:updated', {
            appointmentId: data.appointmentId,
            updatedBy: user.userId,
            timestamp: new Date().toISOString(),
          });
        } catch (error) {
          logger.error('Error handling appointment update:', error);
          socket.emit('error', { message: 'Failed to update appointment' });
        }
      });

      // Handle real-time availability checks
      socket.on('availability:check', async (data) => {
        try {
          // Check availability and respond
          const availability = await this.checkAvailability(data);
          socket.emit('availability:result', availability);
        } catch (error) {
          logger.error('Error checking availability:', error);
          socket.emit('error', { message: 'Failed to check availability' });
        }
      });

      // Handle disconnect
      socket.on('disconnect', (reason) => {
        logger.info(`User ${user.userId} disconnected: ${reason}`);
      });
    });
  }

  // Method to broadcast notifications
  public broadcastToTenant(tenantId: string, event: string, data: any) {
    this.io.to(`tenant:${tenantId}`).emit(event, data);
  }

  // Method to send to specific user
  public sendToUser(userId: string, event: string, data: any) {
    this.io.to(`user:${userId}`).emit(event, data);
  }

  private async checkAvailability(data: { staffId: string; date: string; serviceId: string }) {
    // Implementation for checking real-time availability
    // This would query the database and return available time slots
    return {
      staffId: data.staffId,
      date: data.date,
      availableSlots: [], // Array of available time slots
    };
  }
}
```

---

## 🔔 Notification Service

### Multi-Channel Notification System
```typescript
// services/notification.service.ts
import { SendGridService } from './providers/sendgrid.service';
import { TwilioService } from './providers/twilio.service';
import { WhatsAppService } from './providers/whatsapp.service';
import { PushNotificationService } from './providers/push-notification.service';
import { NotificationTemplate, NotificationChannel } from '../types/notification.types';

export class NotificationService {
  private emailService = new SendGridService();
  private smsService = new TwilioService();
  private whatsappService = new WhatsAppService();
  private pushService = new PushNotificationService();

  async sendNotification(
    recipient: {
      email?: string;
      phone?: string;
      userId?: string;
    },
    template: NotificationTemplate,
    channels: NotificationChannel[],
    options: {
      tenantId: string;
      priority?: 'low' | 'normal' | 'high';
      scheduledAt?: Date;
    } = { tenantId: '' }
  ) {
    const results = await Promise.allSettled(
      channels.map(channel => this.sendToChannel(recipient, template, channel, options))
    );

    // Log results and handle failures
    results.forEach((result, index) => {
      if (result.status === 'rejected') {
        console.error(`Failed to send ${channels[index]} notification:`, result.reason);
      }
    });

    return results;
  }

  private async sendToChannel(
    recipient: any,
    template: NotificationTemplate,
    channel: NotificationChannel,
    options: any
  ) {
    switch (channel) {
      case 'email':
        if (!recipient.email) throw new Error('Email address required');
        return this.emailService.sendEmail(recipient.email, template, options);

      case 'sms':
        if (!recipient.phone) throw new Error('Phone number required');
        return this.smsService.sendSMS(recipient.phone, template, options);

      case 'whatsapp':
        if (!recipient.phone) throw new Error('Phone number required');
        return this.whatsappService.sendWhatsAppMessage(recipient.phone, template, options);

      case 'push':
        if (!recipient.userId) throw new Error('User ID required');
        return this.pushService.sendPushNotification(recipient.userId, template, options);

      default:
        throw new Error(`Unsupported notification channel: ${channel}`);
    }
  }

  async sendAppointmentReminder(appointment: any) {
    const template = {
      type: 'appointment_reminder',
      subject: 'Appointment Reminder',
      content: {
        email: {
          html: `<p>Hi ${appointment.client.firstName},</p>
                 <p>This is a reminder about your appointment tomorrow at ${appointment.startTime}.</p>
                 <p>Service: ${appointment.service.name}</p>
                 <p>Staff: ${appointment.staff.firstName} ${appointment.staff.lastName}</p>`,
          text: `Hi ${appointment.client.firstName}, this is a reminder about your appointment tomorrow at ${appointment.startTime}.`,
        },
        sms: `Reminder: Your appointment tomorrow at ${appointment.startTime} for ${appointment.service.name}. Reply CANCEL to reschedule.`,
      },
    };

    await this.sendNotification(
      {
        email: appointment.client.email,
        phone: appointment.client.phone,
        userId: appointment.client.id,
      },
      template,
      ['email', 'sms', 'push'],
      { tenantId: appointment.tenantId, priority: 'high' }
    );
  }
}
```

---

## 💳 Payment Integration

### Payment Service Architecture
```typescript
// services/payment.service.ts
import Stripe from 'stripe';
import { PaymentIntent, PaymentMethod } from '../types/payment.types';
import { logger } from '../utils/logger';

export class PaymentService {
  private stripe: Stripe;

  constructor() {
    this.stripe = new Stripe(process.env.STRIPE_SECRET_KEY!, {
      apiVersion: '2023-10-16',
    });
  }

  async createPaymentIntent(data: {
    amount: number;
    currency: string;
    tenantId: string;
    appointmentId: string;
    metadata?: Record<string, string>;
  }): Promise<PaymentIntent> {
    try {
      const paymentIntent = await this.stripe.paymentIntents.create({
        amount: Math.round(data.amount * 100), // Convert to cents
        currency: data.currency.toLowerCase(),
        metadata: {
          tenantId: data.tenantId,
          appointmentId: data.appointmentId,
          ...data.metadata,
        },
        automatic_payment_methods: {
          enabled: true,
        },
      });

      return {
        id: paymentIntent.id,
        clientSecret: paymentIntent.client_secret!,
        amount: paymentIntent.amount,
        currency: paymentIntent.currency,
        status: paymentIntent.status,
        metadata: paymentIntent.metadata,
      };
    } catch (error) {
      logger.error('Error creating payment intent:', error);
      throw new Error('Failed to create payment intent');
    }
  }

  async confirmPayment(paymentIntentId: string): Promise<PaymentIntent> {
    try {
      const paymentIntent = await this.stripe.paymentIntents.retrieve(paymentIntentId);

      return {
        id: paymentIntent.id,
        clientSecret: paymentIntent.client_secret!,
        amount: paymentIntent.amount,
        currency: paymentIntent.currency,
        status: paymentIntent.status,
        metadata: paymentIntent.metadata,
      };
    } catch (error) {
      logger.error('Error confirming payment:', error);
      throw new Error('Failed to confirm payment');
    }
  }

  async processRefund(paymentIntentId: string, amount?: number): Promise<void> {
    try {
      const refund = await this.stripe.refunds.create({
        payment_intent: paymentIntentId,
        amount: amount ? Math.round(amount * 100) : undefined,
      });

      logger.info(`Refund processed: ${refund.id} for payment intent: ${paymentIntentId}`);
    } catch (error) {
      logger.error('Error processing refund:', error);
      throw new Error('Failed to process refund');
    }
  }

  async createCustomer(data: {
    email: string;
    name: string;
    tenantId: string;
    userId: string;
  }): Promise<string> {
    try {
      const customer = await this.stripe.customers.create({
        email: data.email,
        name: data.name,
        metadata: {
          tenantId: data.tenantId,
          userId: data.userId,
        },
      });

      return customer.id;
    } catch (error) {
      logger.error('Error creating Stripe customer:', error);
      throw new Error('Failed to create customer');
    }
  }

  async handleWebhook(event: Stripe.Event): Promise<void> {
    try {
      switch (event.type) {
        case 'payment_intent.succeeded':
          await this.handlePaymentSucceeded(event.data.object as Stripe.PaymentIntent);
          break;
        case 'payment_intent.payment_failed':
          await this.handlePaymentFailed(event.data.object as Stripe.PaymentIntent);
          break;
        case 'charge.dispute.created':
          await this.handleDisputeCreated(event.data.object as Stripe.Dispute);
          break;
        default:
          logger.info(`Unhandled webhook event type: ${event.type}`);
      }
    } catch (error) {
      logger.error('Error handling webhook:', error);
      throw error;
    }
  }

  private async handlePaymentSucceeded(paymentIntent: Stripe.PaymentIntent) {
    const appointmentId = paymentIntent.metadata.appointmentId;
    if (!appointmentId) return;

    // Update appointment payment status
    await this.updateAppointmentPaymentStatus(appointmentId, 'paid', paymentIntent.id);

    // Send confirmation notification
    await this.sendPaymentConfirmation(appointmentId);
  }

  private async handlePaymentFailed(paymentIntent: Stripe.PaymentIntent) {
    const appointmentId = paymentIntent.metadata.appointmentId;
    if (!appointmentId) return;

    // Update appointment payment status
    await this.updateAppointmentPaymentStatus(appointmentId, 'failed', paymentIntent.id);

    // Send failure notification
    await this.sendPaymentFailureNotification(appointmentId);
  }

  private async handleDisputeCreated(dispute: Stripe.Dispute) {
    logger.warn(`Payment dispute created: ${dispute.id} for charge: ${dispute.charge}`);
    // Notify administrators about the dispute
    await this.notifyAdminsAboutDispute(dispute);
  }

  // Private helper methods
  private async updateAppointmentPaymentStatus(appointmentId: string, status: string, paymentIntentId: string) {
    // Implementation to update appointment in database
  }

  private async sendPaymentConfirmation(appointmentId: string) {
    // Implementation to send confirmation notification
  }

  private async sendPaymentFailureNotification(appointmentId: string) {
    // Implementation to send failure notification
  }

  private async notifyAdminsAboutDispute(dispute: Stripe.Dispute) {
    // Implementation to notify administrators
  }
}
```

---

## 📈 Analytics & Reporting

### Reporting Service
```typescript
// services/report.service.ts
import { Pool } from 'pg';
import { ReportConfig, ReportData } from '../types/report.types';
import { logger } from '../utils/logger';

export class ReportService {
  constructor(private db: Pool) {}

  async generateReport(config: ReportConfig): Promise<ReportData> {
    try {
      const query = this.buildQuery(config);
      const result = await this.db.query(query);

      return {
        data: result.rows,
        metadata: {
          generatedAt: new Date().toISOString(),
          recordCount: result.rows.length,
          config,
        },
      };
    } catch (error) {
      logger.error('Error generating report:', error);
      throw new Error('Failed to generate report');
    }
  }

  private buildQuery(config: ReportConfig): string {
    let query = `
      SELECT
        ${config.select.join(', ')}
      FROM ${config.from}
    `;

    if (config.joins && config.joins.length > 0) {
      config.joins.forEach(join => {
        query += ` ${join.type} JOIN ${join.table} ON ${join.on}`;
      });
    }

    const whereConditions: string[] = [];

    // Add tenant filtering
    if (config.tenantId) {
      whereConditions.push(`tenant_id = '${config.tenantId}'`);
    }

    // Add date range filtering
    if (config.dateRange) {
      if (config.dateRange.startDate) {
        whereConditions.push(`DATE(${config.dateRange.field}) >= '${config.dateRange.startDate}'`);
      }
      if (config.dateRange.endDate) {
        whereConditions.push(`DATE(${config.dateRange.field}) <= '${config.dateRange.endDate}'`);
      }
    }

    // Add additional filters
    if (config.where && config.where.length > 0) {
      whereConditions.push(...config.where);
    }

    if (whereConditions.length > 0) {
      query += ` WHERE ${whereConditions.join(' AND ')}`;
    }

    if (config.groupBy && config.groupBy.length > 0) {
      query += ` GROUP BY ${config.groupBy.join(', ')}`;
    }

    if (config.having && config.having.length > 0) {
      query += ` HAVING ${config.having.join(' AND ')}`;
    }

    if (config.orderBy && config.orderBy.length > 0) {
      query += ` ORDER BY ${config.orderBy.map(o => `${o.field} ${o.direction}`).join(', ')}`;
    }

    if (config.limit) {
      query += ` LIMIT ${config.limit}`;
    }

    if (config.offset) {
      query += ` OFFSET ${config.offset}`;
    }

    return query;
  }

  // Predefined report methods
  async getRevenueReport(tenantId: string, startDate: string, endDate: string) {
    const config: ReportConfig = {
      select: [
        'DATE(created_at) as date',
        'SUM(amount) as revenue',
        'COUNT(*) as transaction_count'
      ],
      from: 'transactions',
      tenantId,
      dateRange: {
        field: 'created_at',
        startDate,
        endDate
      },
      groupBy: ['DATE(created_at)'],
      orderBy: [{ field: 'date', direction: 'ASC' }]
    };

    return this.generateReport(config);
  }

  async getServicePerformanceReport(tenantId: string, startDate: string, endDate: string) {
    const config: ReportConfig = {
      select: [
        's.name as service_name',
        'COUNT(a.id) as appointment_count',
        'SUM(s.price) as total_revenue',
        'AVG(s.price) as average_price'
      ],
      from: 'appointments a',
      tenantId,
      joins: [
        {
          type: 'JOIN',
          table: 'services s',
          on: 'a.service_id = s.id'
        }
      ],
      dateRange: {
        field: 'a.start_time',
        startDate,
        endDate
      },
      where: ["a.status = 'completed'"],
      groupBy: ['s.id', 's.name'],
      orderBy: [{ field: 'appointment_count', direction: 'DESC' }]
    };

    return this.generateReport(config);
  }

  async getClientRetentionReport(tenantId: string, startDate: string, endDate: string) {
    const config: ReportConfig = {
      select: [
        'c.first_name',
        'c.last_name',
        'c.email',
        'COUNT(DISTINCT DATE(a.start_time)) as visit_days',
        'COUNT(a.id) as total_appointments',
        'MAX(a.start_time) as last_visit',
        'SUM(s.price) as total_spent'
      ],
      from: 'appointments a',
      tenantId,
      joins: [
        {
          type: 'JOIN',
          table: 'users c',
          on: 'a.client_id = c.id'
        },
        {
          type: 'JOIN',
          table: 'services s',
          on: 'a.service_id = s.id'
        }
      ],
      dateRange: {
        field: 'a.start_time',
        startDate,
        endDate
      },
      where: ["a.status = 'completed'"],
      groupBy: ['c.id', 'c.first_name', 'c.last_name', 'c.email'],
      orderBy: [{ field: 'total_spent', direction: 'DESC' }],
      limit: 100
    };

    return this.generateReport(config);
  }
}
```

---

## 🔒 Security Implementation

### Security Middleware
```typescript
// middleware/security.middleware.ts
import { Request, Response, NextFunction } from 'express';
import helmet from 'helmet';
import rateLimit from 'express-rate-limit';
import { config } from '../config';

// Rate limiting configurations
export const createRateLimiter = (windowMs: number, max: number, message: string) => {
  return rateLimit({
    windowMs,
    max,
    message: { error: message },
    standardHeaders: true,
    legacyHeaders: false,
  });
};

// Different rate limits for different endpoints
export const authRateLimit = createRateLimiter(
  15 * 60 * 1000, // 15 minutes
  5, // 5 attempts
  'Too many authentication attempts, please try again later.'
);

export const generalRateLimit = createRateLimiter(
  15 * 60 * 1000, // 15 minutes
  100, // 100 requests
  'Too many requests from this IP, please try again later.'
);

export const uploadRateLimit = createRateLimiter(
  60 * 1000, // 1 minute
  10, // 10 uploads
  'Too many upload attempts, please try again later.'
);

// Input sanitization middleware
export const sanitizeInput = (req: Request, res: Response, next: NextFunction) => {
  // Sanitize request body
  if (req.body) {
    req.body = sanitizeObject(req.body);
  }

  // Sanitize query parameters
  if (req.query) {
    req.query = sanitizeObject(req.query);
  }

  next();
};

// SQL injection prevention
export const preventSQLInjection = (req: Request, res: Response, next: NextFunction) => {
  const sqlInjectionPatterns = [
    /(\%27)|(\')|(\-\-)|(\%23)|(#)/i,
    /((\%3D)|(=))[^\n]*((\%27)|(\')|(\-\-)|(\%3B)|(;))/i,
    /\w*((\%27)|(\'))((\%6F)|o|(\%4F))((\%72)|r|(\%52))/i,
    /((\%27)|(\'))union/ix,
    /exec(\s|\+)+(s|x)p\w+/ix,
    /UNION[^a-zA-Z]/i,
    /SELECT[^a-zA-Z]/i,
    /INSERT[^a-zA-Z]/i,
    /DELETE[^a-zA-Z]/i,
    /UPDATE[^a-zA-Z]/i,
    /DROP[^a-zA-Z]/i,
  ];

  const checkString = (str: string): boolean => {
    return sqlInjectionPatterns.some(pattern => pattern.test(str));
  };

  const checkObject = (obj: any): boolean => {
    if (typeof obj === 'string') {
      return checkString(obj);
    }

    if (typeof obj === 'object' && obj !== null) {
      return Object.values(obj).some(value => checkObject(value));
    }

    return false;
  };

  if (checkObject(req.body) || checkObject(req.query) || checkObject(req.params)) {
    return res.status(400).json({ error: 'Invalid input detected' });
  }

  next();
};

// XSS prevention
export const preventXSS = (req: Request, res: Response, next: NextFunction) => {
  const xssPatterns = [
    /<script\b[^<]*(?:(?!<\/script>)<[^<]*)*<\/script>/gi,
    /<iframe\b[^<]*(?:(?!<\/iframe>)<[^<]*)*<\/iframe>/gi,
    /javascript:/gi,
    /on\w+\s*=/gi,
  ];

  const sanitizeString = (str: string): string => {
    return xssPatterns.reduce((sanitized, pattern) => {
      return sanitized.replace(pattern, '');
    }, str);
  };

  const sanitizeObject = (obj: any): any => {
    if (typeof obj === 'string') {
      return sanitizeString(obj);
    }

    if (typeof obj === 'object' && obj !== null) {
      const sanitized: any = {};
      for (const [key, value] of Object.entries(obj)) {
        sanitized[key] = sanitizeObject(value);
      }
      return sanitized;
    }

    return obj;
  };

  if (req.body) {
    req.body = sanitizeObject(req.body);
  }

  if (req.query) {
    req.query = sanitizeObject(req.query);
  }

  next();
};
```

### Data Encryption
```typescript
// services/encryption.service.ts
import crypto from 'crypto';
import { config } from '../config';

export class EncryptionService {
  private readonly algorithm = 'aes-256-gcm';
  private readonly keyLength = 32;

  encrypt(text: string): { encrypted: string; iv: string; tag: string } {
    const iv = crypto.randomBytes(16);
    const cipher = crypto.createCipher(this.algorithm, config.encryption.key);
    cipher.setAAD(Buffer.from('salon-saas', 'utf8'));

    let encrypted = cipher.update(text, 'utf8', 'hex');
    encrypted += cipher.final('hex');

    const tag = cipher.getAuthTag();

    return {
      encrypted,
      iv: iv.toString('hex'),
      tag: tag.toString('hex'),
    };
  }

  decrypt(encryptedData: { encrypted: string; iv: string; tag: string }): string {
    const decipher = crypto.createDecipher(this.algorithm, config.encryption.key);
    decipher.setAAD(Buffer.from('salon-saas', 'utf8'));
    decipher.setAuthTag(Buffer.from(encryptedData.tag, 'hex'));

    let decrypted = decipher.update(encryptedData.encrypted, 'hex', 'utf8');
    decrypted += decipher.final('utf8');

    return decrypted;
  }

  hashPassword(password: string): Promise<string> {
    return new Promise((resolve, reject) => {
      const salt = crypto.randomBytes(16).toString('hex');
      crypto.pbkdf2(password, salt, 10000, 64, 'sha512', (err, derivedKey) => {
        if (err) reject(err);
        resolve(`${salt}:${derivedKey.toString('hex')}`);
      });
    });
  }

  async verifyPassword(password: string, hash: string): Promise<boolean> {
    return new Promise((resolve, reject) => {
      const [salt, key] = hash.split(':');
      crypto.pbkdf2(password, salt, 10000, 64, 'sha512', (err, derivedKey) => {
        if (err) reject(err);
        resolve(key === derivedKey.toString('hex'));
      });
    });
  }
}
```

---

## 🚀 Deployment Architecture

### Docker Configuration
```dockerfile
# Dockerfile
FROM node:20-alpine AS base

# Install dependencies
FROM base AS deps
WORKDIR /app
COPY package.json pnpm-lock.yaml ./
RUN corepack enable pnpm && pnpm install --frozen-lockfile

# Build the application
FROM base AS builder
WORKDIR /app
COPY --from=deps /app/node_modules ./node_modules
COPY . .

# Build TypeScript
RUN npm run build

# Production image
FROM base AS runner
WORKDIR /app

ENV NODE_ENV=production

# Create non-root user
RUN addgroup --system --gid 1001 nodejs
RUN adduser --system --uid 1001 nodejs

# Copy built application
COPY --from=builder --chown=nodejs:nodejs /app/dist ./dist
COPY --from=builder --chown=nodejs:nodejs /app/node_modules ./node_modules
COPY --from=builder --chown=nodejs:nodejs /app/package.json ./package.json

# Switch to non-root user
USER nodejs

# Health check
HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
  CMD curl -f http://localhost:3000/health || exit 1

EXPOSE 3000

CMD ["node", "dist/app.js"]
```

### Docker Compose for Development
```yaml
# docker-compose.yml
version: '3.8'

services:
  api:
    build:
      context: .
      dockerfile: Dockerfile
    ports:
      - "3000:3000"
    environment:
      - NODE_ENV=development
      - DB_HOST=postgres
      - REDIS_HOST=redis
      - DB_PASSWORD=postgres
      - REDIS_PASSWORD=redis
    depends_on:
      - postgres
      - redis
    volumes:
      - .:/app
      - /app/node_modules

  postgres:
    image: postgres:15-alpine
    environment:
      - POSTGRES_DB=salon_saas
      - POSTGRES_USER=postgres
      - POSTGRES_PASSWORD=postgres
    ports:
      - "5432:5432"
    volumes:
      - postgres_data:/var/lib/postgresql/data

  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"
    command: redis-server --requirepass redis

  worker:
    build:
      context: .
      dockerfile: Dockerfile
    command: npm run worker
    environment:
      - NODE_ENV=development
      - DB_HOST=postgres
      - REDIS_HOST=redis
      - DB_PASSWORD=postgres
      - REDIS_PASSWORD=redis
    depends_on:
      - postgres
      - redis

volumes:
  postgres_data:
```

### CI/CD Pipeline
```yaml
# .github/workflows/deploy.yml
name: Deploy to Production

on:
  push:
    branches: [main]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - uses: actions/setup-node@v3
        with:
          node-version: '20'
          cache: 'npm'

      - run: npm ci
      - run: npm run lint
      - run: npm run test:unit
      - run: npm run test:integration

  build:
    needs: test
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - uses: docker/setup-buildx-action@v2

      - name: Login to Docker Hub
        uses: docker/login-action@v2
        with:
          username: ${{ secrets.DOCKER_USERNAME }}
          password: ${{ secrets.DOCKER_PASSWORD }}

      - name: Build and push
        uses: docker/build-push-action@v4
        with:
          context: .
          push: true
          tags: salon-saas/api:latest

  deploy:
    needs: build
    runs-on: ubuntu-latest
    steps:
      - name: Deploy to production
        uses: appleboy/ssh-action@v0.1.5
        with:
          host: ${{ secrets.PRODUCTION_HOST }}
          username: ${{ secrets.PRODUCTION_USER }}
          key: ${{ secrets.PRODUCTION_SSH_KEY }}
          script: |
            cd /opt/salon-saas
            docker-compose pull
            docker-compose up -d
            docker system prune -f
```

---

## 📊 Monitoring & Observability

### Metrics Collection
```typescript
// monitoring/metrics.service.ts
import { register, Counter, Histogram, Gauge } from 'prom-client';
import { logger } from '../utils/logger';

// Create metrics
export const httpRequestsTotal = new Counter({
  name: 'http_requests_total',
  help: 'Total number of HTTP requests',
  labelNames: ['method', 'route', 'status_code'],
});

export const httpRequestDuration = new Histogram({
  name: 'http_request_duration_seconds',
  help: 'HTTP request duration in seconds',
  labelNames: ['method', 'route'],
  buckets: [0.1, 0.3, 0.5, 0.7, 1, 3, 5, 7, 10],
});

export const activeConnections = new Gauge({
  name: 'active_connections',
  help: 'Number of active connections',
});

export const databaseConnections = new Gauge({
  name: 'database_connections',
  help: 'Number of active database connections',
});

export const queueJobs = new Gauge({
  name: 'queue_jobs',
  help: 'Number of jobs in queue',
  labelNames: ['queue', 'status'],
});

export class MetricsService {
  static recordHttpRequest(method: string, route: string, statusCode: number, duration: number) {
    httpRequestsTotal.inc({ method, route, status_code: statusCode.toString() });
    httpRequestDuration.observe({ method, route }, duration / 1000);
  }

  static incrementActiveConnections() {
    activeConnections.inc();
  }

  static decrementActiveConnections() {
    activeConnections.dec();
  }

  static updateDatabaseConnections(count: number) {
    databaseConnections.set(count);
  }

  static updateQueueJobs(queue: string, status: string, count: number) {
    queueJobs.set({ queue, status }, count);
  }

  static getMetrics() {
    return register.metrics();
  }
}
```

### Health Checks
```typescript
// health/health.controller.ts
import { Request, Response } from 'express';
import { checkDatabaseHealth } from '../database/connection';
import { checkRedisHealth } from '../services/redis.service';
import { checkExternalServiceHealth } from '../services/external-health.service';
import { MetricsService } from '../monitoring/metrics.service';

export class HealthController {
  async basicHealthCheck(req: Request, res: Response) {
    res.json({
      status: 'healthy',
      timestamp: new Date().toISOString(),
      uptime: process.uptime(),
      version: process.env.npm_package_version || '1.0.0',
    });
  }

  async detailedHealthCheck(req: Request, res: Response) {
    const [dbHealth, redisHealth, externalHealth] = await Promise.all([
      checkDatabaseHealth(),
      checkRedisHealth(),
      checkExternalServiceHealth(),
    ]);

    const health = {
      status: 'healthy',
      timestamp: new Date().toISOString(),
      uptime: process.uptime(),
      version: process.env.npm_package_version || '1.0.0',
      checks: {
        database: dbHealth,
        redis: redisHealth,
        external: externalHealth,
      },
      metrics: {
        activeConnections: MetricsService.getActiveConnections(),
        databaseConnections: MetricsService.getDatabaseConnections(),
      },
    };

    // Determine overall health status
    const isHealthy = Object.values(health.checks).every(check => check.healthy);

    if (!isHealthy) {
      health.status = 'unhealthy';
      return res.status(503).json(health);
    }

    res.json(health);
  }

  async readinessCheck(req: Request, res: Response) {
    // Check if application is ready to serve traffic
    const dbHealth = await checkDatabaseHealth();
    const redisHealth = await checkRedisHealth();

    if (dbHealth.healthy && redisHealth.healthy) {
      res.json({ status: 'ready' });
    } else {
      res.status(503).json({ status: 'not ready' });
    }
  }

  async livenessCheck(req: Request, res: Response) {
    // Check if application is alive
    res.json({ status: 'alive' });
  }
}
```

---

## 🎯 Quality Standards & Best Practices

### Code Quality Standards
- **TypeScript Coverage**: 100% typed codebase with strict mode enabled
- **Test Coverage**: > 90% line coverage for critical business logic
- **ESLint Rules**: Zero warnings on build with comprehensive rule set
- **Code Reviews**: All code changes require peer review
- **Documentation**: All public APIs must have comprehensive documentation

### Performance Standards
- **API Response Time**: < 200ms for 95th percentile
- **Database Query Time**: < 100ms for optimized queries
- **Memory Usage**: < 512MB per instance under normal load
- **CPU Usage**: < 70% average under normal load
- **Throughput**: 1000+ requests per second capability

### Security Standards
- **Authentication**: MFA for all admin accounts
- **Authorization**: Principle of least privilege
- **Data Encryption**: AES-256 for data at rest, TLS 1.3 for data in transit
- **Vulnerability Scanning**: Regular dependency and code scanning
- **Compliance**: GDPR, SOC 2, PCI DSS compliance

### Reliability Standards
- **Uptime SLA**: 99.9% availability target
- **Error Rate**: < 0.1% for all API endpoints
- **Backup Recovery**: < 1 hour RTO, < 15 minutes RPO
- **Disaster Recovery**: Automated failover and recovery procedures
- **Monitoring**: 24/7 monitoring with alerting

---

## 🔄 Future Architecture Considerations

### Microservices Migration Path
- **Service Boundaries**: Clear domain-driven service boundaries
- **API Gateway**: Centralized routing and load balancing
- **Service Mesh**: Inter-service communication management
- **Distributed Tracing**: End-to-end request tracing
- **Circuit Breakers**: Fault tolerance and resilience patterns

### Advanced Features
- **Machine Learning**: Predictive analytics and recommendations
- **GraphQL**: Flexible API queries for frontend optimization
- **Event Sourcing**: Complete audit trail and state reconstruction
- **CQRS**: Command Query Responsibility Segregation
- **Multi-Region**: Global deployment for low latency

### Scalability Enhancements
- **Database Sharding**: Horizontal data partitioning
- **Read Replicas**: Read scaling for analytics
- **CDN Integration**: Global content delivery
- **Edge Computing**: Localized processing
- **Serverless**: Event-driven architecture components

---

*Document Version*: 1.0
*Last Updated*: October 2025
*Architecture Team*: Backend Engineering
*Review Status*: Ready for Implementation
*Dependencies*: Frontend_Architecture.md, Backend_PRD.md