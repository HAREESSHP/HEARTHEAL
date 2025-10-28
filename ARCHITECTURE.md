# HeartHeal - System Architecture 🏗️

## High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                         CLIENT LAYER                             │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐          │
│  │   Browser    │  │   Mobile     │  │   Tablet     │          │
│  │  (Desktop)   │  │   Browser    │  │   Browser    │          │
│  └──────────────┘  └──────────────┘  └──────────────┘          │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                      PRESENTATION LAYER                          │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │              HTML Templates + CSS + JavaScript            │  │
│  │  • index.html          • dashboard.html                   │  │
│  │  • login.html          • community.html                   │  │
│  │  • register.html       • chat.html                        │  │
│  │  • doctor_dashboard    • admin_dashboard                  │  │
│  └──────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                      APPLICATION LAYER                           │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │                    Flask Application                      │  │
│  │                       (app.py)                            │  │
│  │                                                            │  │
│  │  ┌────────────────────────────────────────────────────┐  │  │
│  │  │              Route Handlers                         │  │  │
│  │  │  • auth_routes.py    • appointment_routes.py       │  │  │
│  │  │  • user_routes.py    • community_routes.py         │  │  │
│  │  │  • doctor_routes.py  • message_routes.py           │  │  │
│  │  │  • admin_routes.py                                  │  │  │
│  │  └────────────────────────────────────────────────────┘  │  │
│  │                                                            │  │
│  │  ┌────────────────────────────────────────────────────┐  │  │
│  │  │              Middleware                             │  │  │
│  │  │  • JWT Authentication                               │  │  │
│  │  │  • CORS Handler                                     │  │  │
│  │  │  • Error Handler                                    │  │  │
│  │  └────────────────────────────────────────────────────┘  │  │
│  └──────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                      BUSINESS LOGIC LAYER                        │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │                    Models (ORM)                           │  │
│  │  • User Model        • Appointment Model                  │  │
│  │  • Doctor Model      • Message Model                      │  │
│  │  • Post Model                                             │  │
│  └──────────────────────────────────────────────────────────┘  │
│                                                                  │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │                    Utilities                              │  │
│  │  • Authentication Helpers                                 │  │
│  │  • Validation Functions                                   │  │
│  │  • Security Utils                                         │  │
│  └──────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                      DATA ACCESS LAYER                           │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │                    MongoDB Driver                         │  │
│  │                     (PyMongo)                             │  │
│  └──────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                      DATABASE LAYER                              │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │                    MongoDB Database                       │  │
│  │                                                            │  │
│  │  Collections:                                             │  │
│  │  • users          • appointments                          │  │
│  │  • doctors        • messages                              │  │
│  │  • posts                                                  │  │
│  └──────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────┐
│                   REAL-TIME COMMUNICATION                        │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │                    Socket.IO Server                       │  │
│  │  • Connection Management                                  │  │
│  │  • Room Management                                        │  │
│  │  • Event Broadcasting                                     │  │
│  └──────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────┘
```

## Component Interaction Flow

### User Registration Flow
```
User Browser
    │
    ├─► POST /api/auth/register/user
    │       │
    │       ├─► Validate Input (auth_routes.py)
    │       │
    │       ├─► Hash Password (bcrypt)
    │       │
    │       ├─► Create User (user.py model)
    │       │       │
    │       │       └─► Insert to MongoDB
    │       │
    │       ├─► Generate JWT Token
    │       │
    │       └─► Return Token + User Data
    │
    └─► Store Token in localStorage
```

### Authentication Flow
```
Client Request
    │
    ├─► Include JWT in Authorization Header
    │
    ├─► Flask-JWT-Extended Middleware
    │       │
    │       ├─► Verify Token Signature
    │       │
    │       ├─► Check Expiration
    │       │
    │       └─► Extract User Identity
    │
    ├─► Route Handler Executes
    │
    └─► Return Response
```

### Real-time Chat Flow
```
User A                          Socket.IO Server                User B
  │                                    │                          │
  ├─► Connect to Server                │                          │
  │       │                            │                          │
  │       └─► socket.on('connect')     │                          │
  │                                    │                          │
  ├─► Join Chat Room                   │                          │
  │       │                            │                          │
  │       └─► emit('join_chat')        │                          │
  │                                    │                          │
  ├─► Send Message                     │                          │
  │       │                            │                          │
  │       └─► emit('send_message')     │                          │
  │                   │                │                          │
  │                   └─► Save to DB   │                          │
  │                   │                │                          │
  │                   └─► Broadcast    ├─► emit('new_message') ──┤
  │                                    │                          │
  │                                    │                          └─► Display Message
```

## Data Flow Diagrams

### Community Post Creation
```
┌─────────────┐
│   User UI   │
└──────┬──────┘
       │ 1. Create Post
       ▼
┌─────────────────────┐
│  community_routes   │
│  POST /posts        │
└──────┬──────────────┘
       │ 2. Validate & Auth
       ▼
┌─────────────────────┐
│   Post Model        │
│   create_post()     │
└──────┬──────────────┘
       │ 3. Insert Document
       ▼
┌─────────────────────┐
│   MongoDB           │
│   posts collection  │
└──────┬──────────────┘
       │ 4. Return Post ID
       ▼
┌─────────────────────┐
│   Response          │
│   201 Created       │
└─────────────────────┘
```

### Appointment Booking
```
┌─────────────┐
│   User      │
└──────┬──────┘
       │ 1. Select Doctor & Time
       ▼
┌─────────────────────┐
│  appointment_routes │
│  POST /book         │
└──────┬──────────────┘
       │ 2. Verify Doctor
       ▼
┌─────────────────────┐
│   Doctor Model      │
│   get_doctor()      │
└──────┬──────────────┘
       │ 3. Check Verified
       ▼
┌─────────────────────┐
│ Appointment Model   │
│ create_appointment()│
└──────┬──────────────┘
       │ 4. Save Appointment
       ▼
┌─────────────────────┐
│   MongoDB           │
│   appointments      │
└──────┬──────────────┘
       │ 5. Notify Doctor
       ▼
┌─────────────────────┐
│   Response          │
│   201 Created       │
└─────────────────────┘
```

## Security Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                      SECURITY LAYERS                             │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  Layer 1: Transport Security                                    │
│  ┌────────────────────────────────────────────────────────┐    │
│  │  • HTTPS (Production)                                   │    │
│  │  • Secure WebSocket (wss://)                            │    │
│  └────────────────────────────────────────────────────────┘    │
│                                                                  │
│  Layer 2: Authentication                                        │
│  ┌────────────────────────────────────────────────────────┐    │
│  │  • JWT Tokens (24h expiration)                          │    │
│  │  • bcrypt Password Hashing                              │    │
│  │  • Token-based Session Management                       │    │
│  └────────────────────────────────────────────────────────┘    │
│                                                                  │
│  Layer 3: Authorization                                         │
│  ┌────────────────────────────────────────────────────────┐    │
│  │  • Role-based Access Control (RBAC)                     │    │
│  │  • Endpoint Protection                                  │    │
│  │  • Resource Ownership Verification                      │    │
│  └────────────────────────────────────────────────────────┘    │
│                                                                  │
│  Layer 4: Input Validation                                      │
│  ┌────────────────────────────────────────────────────────┐    │
│  │  • Email Format Validation                              │    │
│  │  • Password Strength Check                              │    │
│  │  • Data Type Validation                                 │    │
│  │  • SQL/NoSQL Injection Prevention                       │    │
│  └────────────────────────────────────────────────────────┘    │
│                                                                  │
│  Layer 5: Data Privacy                                          │
│  ┌────────────────────────────────────────────────────────┐    │
│  │  • Anonymous Username Support                           │    │
│  │  • Optional Post Anonymity                              │    │
│  │  • Secure Message Storage                               │    │
│  └────────────────────────────────────────────────────────┘    │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

## Database Schema

```
┌─────────────────────────────────────────────────────────────────┐
│                      MongoDB Collections                         │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  users                                                           │
│  ┌────────────────────────────────────────────────────────┐    │
│  │  _id: ObjectId                                          │    │
│  │  name: String                                           │    │
│  │  email: String (unique, indexed)                        │    │
│  │  password: String (hashed)                              │    │
│  │  anonymous_username: String                             │    │
│  │  role: String (user/doctor/admin)                       │    │
│  │  mood_history: Array                                    │    │
│  │  healing_progress: Number (0-100)                       │    │
│  │  created_at: DateTime                                   │    │
│  │  is_active: Boolean                                     │    │
│  └────────────────────────────────────────────────────────┘    │
│                                                                  │
│  doctors                                                         │
│  ┌────────────────────────────────────────────────────────┐    │
│  │  _id: ObjectId                                          │    │
│  │  name: String                                           │    │
│  │  email: String (unique, indexed)                        │    │
│  │  password: String (hashed)                              │    │
│  │  specialization: String                                 │    │
│  │  license_number: String                                 │    │
│  │  is_verified: Boolean                                   │    │
│  │  availability: Array                                    │    │
│  │  rating: Number                                         │    │
│  │  total_consultations: Number                            │    │
│  │  created_at: DateTime                                   │    │
│  └────────────────────────────────────────────────────────┘    │
│                                                                  │
│  appointments                                                    │
│  ┌────────────────────────────────────────────────────────┐    │
│  │  _id: ObjectId                                          │    │
│  │  user_id: ObjectId (ref: users, indexed)               │    │
│  │  doctor_id: ObjectId (ref: doctors, indexed)           │    │
│  │  scheduled_time: DateTime (indexed)                     │    │
│  │  notes: String                                          │    │
│  │  status: String (pending/confirmed/completed/cancelled) │    │
│  │  created_at: DateTime                                   │    │
│  │  updated_at: DateTime                                   │    │
│  └────────────────────────────────────────────────────────┘    │
│                                                                  │
│  messages                                                        │
│  ┌────────────────────────────────────────────────────────┐    │
│  │  _id: ObjectId                                          │    │
│  │  sender_id: ObjectId (indexed)                          │    │
│  │  receiver_id: ObjectId (indexed)                        │    │
│  │  content: String                                        │    │
│  │  message_type: String                                   │    │
│  │  is_read: Boolean                                       │    │
│  │  created_at: DateTime (indexed)                         │    │
│  └────────────────────────────────────────────────────────┘    │
│                                                                  │
│  posts                                                           │
│  ┌────────────────────────────────────────────────────────┐    │
│  │  _id: ObjectId                                          │    │
│  │  user_id: ObjectId (ref: users)                         │    │
│  │  content: String                                        │    │
│  │  category: String (indexed)                             │    │
│  │  is_anonymous: Boolean                                  │    │
│  │  likes: Number                                          │    │
│  │  comments: Array                                        │    │
│  │  is_reported: Boolean (indexed)                         │    │
│  │  created_at: DateTime (indexed)                         │    │
│  │  updated_at: DateTime                                   │    │
│  └────────────────────────────────────────────────────────┘    │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

## Deployment Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                      PRODUCTION DEPLOYMENT                       │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  ┌────────────────────────────────────────────────────────┐    │
│  │                    Load Balancer                        │    │
│  │                  (Nginx/Cloud LB)                       │    │
│  └────────────────────┬───────────────────────────────────┘    │
│                       │                                         │
│         ┌─────────────┼─────────────┐                          │
│         │             │             │                          │
│         ▼             ▼             ▼                          │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐                     │
│  │ Instance │  │ Instance │  │ Instance │                     │
│  │    1     │  │    2     │  │    3     │                     │
│  │          │  │          │  │          │                     │
│  │ Gunicorn │  │ Gunicorn │  │ Gunicorn │                     │
│  │ Eventlet │  │ Eventlet │  │ Eventlet │                     │
│  └────┬─────┘  └────┬─────┘  └────┬─────┘                     │
│       │             │             │                            │
│       └─────────────┼─────────────┘                            │
│                     │                                          │
│                     ▼                                          │
│  ┌────────────────────────────────────────────────────────┐   │
│  │              MongoDB Atlas Cluster                      │   │
│  │                (Replica Set)                            │   │
│  │  ┌──────────┐  ┌──────────┐  ┌──────────┐             │   │
│  │  │ Primary  │  │Secondary │  │Secondary │             │   │
│  │  └──────────┘  └──────────┘  └──────────┘             │   │
│  └────────────────────────────────────────────────────────┘   │
│                                                                │
│  ┌────────────────────────────────────────────────────────┐   │
│  │              Static Assets (CDN)                        │   │
│  │              • CSS Files                                │   │
│  │              • JavaScript Files                         │   │
│  │              • Images                                   │   │
│  └────────────────────────────────────────────────────────┘   │
│                                                                │
└────────────────────────────────────────────────────────────────┘
```

## Technology Stack Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                      TECHNOLOGY STACK                            │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  Frontend                                                        │
│  ├─ HTML5                                                        │
│  ├─ CSS3 (Custom Variables, Flexbox, Grid)                      │
│  ├─ JavaScript (ES6+)                                            │
│  └─ Socket.IO Client                                             │
│                                                                  │
│  Backend                                                         │
│  ├─ Python 3.8+                                                  │
│  ├─ Flask 3.0.0                                                  │
│  ├─ Flask-SocketIO 5.3.5                                         │
│  ├─ Flask-JWT-Extended 4.6.0                                     │
│  ├─ Flask-CORS 4.0.0                                             │
│  └─ Gunicorn 21.2.0                                              │
│                                                                  │
│  Database                                                        │
│  ├─ MongoDB 4.6+                                                 │
│  └─ PyMongo 4.6.1                                                │
│                                                                  │
│  Security                                                        │
│  ├─ bcrypt 4.1.2                                                 │
│  ├─ JWT Tokens                                                   │
│  └─ HTTPS/TLS                                                    │
│                                                                  │
│  Real-time                                                       │
│  ├─ Socket.IO                                                    │
│  └─ Eventlet 0.33.3                                              │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

---

This architecture provides:
- ✅ Scalability
- ✅ Security
- ✅ Real-time capabilities
- ✅ Maintainability
- ✅ Performance
- ✅ Reliability
