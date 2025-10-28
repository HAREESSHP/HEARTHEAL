# HeartHeal API Testing Guide 🧪

## Quick Start Testing

### 1. Start the Server
```bash
python app.py
```

### 2. Test with cURL or Postman

## Authentication Endpoints

### Register User
```bash
curl -X POST http://localhost:5000/api/auth/register/user \
  -H "Content-Type: application/json" \
  -d '{
    "name": "John Doe",
    "email": "john@example.com",
    "password": "password123",
    "anonymous_username": "HealingHeart"
  }'
```

### Register Doctor
```bash
curl -X POST http://localhost:5000/api/auth/register/doctor \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Dr. Jane Smith",
    "email": "jane@example.com",
    "password": "password123",
    "specialization": "Clinical Psychologist",
    "license_number": "PSY12345"
  }'
```

### Login User
```bash
curl -X POST http://localhost:5000/api/auth/login/user \
  -H "Content-Type: application/json" \
  -d '{
    "email": "john@example.com",
    "password": "password123"
  }'
```

Response will include `access_token` - save this for authenticated requests!

### Login Admin
```bash
curl -X POST http://localhost:5000/api/auth/login/user \
  -H "Content-Type: application/json" \
  -d '{
    "email": "admin@heartheal.com",
    "password": "admin123"
  }'
```

## User Endpoints (Requires Authentication)

### Get User Profile
```bash
curl -X GET http://localhost:5000/api/user/profile \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

### Update Mood
```bash
curl -X POST http://localhost:5000/api/user/mood \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "mood": "happy",
    "activity": "Meditation"
  }'
```

### Update Healing Progress
```bash
curl -X POST http://localhost:5000/api/user/healing-progress \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "progress": 75
  }'
```

### Get Dashboard
```bash
curl -X GET http://localhost:5000/api/user/dashboard \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

## Community Endpoints

### Get Posts
```bash
curl -X GET http://localhost:5000/api/community/posts \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

### Get Posts by Category
```bash
curl -X GET "http://localhost:5000/api/community/posts?category=Moving%20On" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

### Create Post
```bash
curl -X POST http://localhost:5000/api/community/posts \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "content": "Feeling better today! The community support has been amazing.",
    "category": "Moving On",
    "is_anonymous": true
  }'
```

### Like Post
```bash
curl -X POST http://localhost:5000/api/community/posts/POST_ID/like \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

### Add Comment
```bash
curl -X POST http://localhost:5000/api/community/posts/POST_ID/comment \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "comment": "Thank you for sharing!",
    "is_anonymous": true
  }'
```

### Report Post
```bash
curl -X POST http://localhost:5000/api/community/posts/POST_ID/report \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

## Doctor Endpoints

### Get Verified Doctors
```bash
curl -X GET http://localhost:5000/api/doctor/list \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

### Get Doctor Profile (Doctor only)
```bash
curl -X GET http://localhost:5000/api/doctor/profile \
  -H "Authorization: Bearer DOCTOR_ACCESS_TOKEN"
```

### Update Availability (Doctor only)
```bash
curl -X POST http://localhost:5000/api/doctor/availability \
  -H "Authorization: Bearer DOCTOR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "availability": ["Monday 9AM-5PM", "Tuesday 9AM-5PM", "Wednesday 9AM-5PM"]
  }'
```

### Get Doctor Appointments (Doctor only)
```bash
curl -X GET http://localhost:5000/api/doctor/appointments \
  -H "Authorization: Bearer DOCTOR_ACCESS_TOKEN"
```

### Update Appointment Status (Doctor only)
```bash
curl -X PUT http://localhost:5000/api/doctor/appointments/APPOINTMENT_ID/status \
  -H "Authorization: Bearer DOCTOR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "status": "confirmed"
  }'
```

## Appointment Endpoints

### Book Appointment
```bash
curl -X POST http://localhost:5000/api/appointments/book \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "doctor_id": "DOCTOR_ID",
    "scheduled_time": "2024-11-01T14:00:00",
    "notes": "Need help with anxiety"
  }'
```

### Get My Appointments
```bash
curl -X GET http://localhost:5000/api/appointments/my-appointments \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

### Cancel Appointment
```bash
curl -X PUT http://localhost:5000/api/appointments/APPOINTMENT_ID/cancel \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

## Message Endpoints

### Send Message
```bash
curl -X POST http://localhost:5000/api/messages/send \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "receiver_id": "RECEIVER_USER_ID",
    "content": "Hello, how are you?"
  }'
```

### Get Conversation
```bash
curl -X GET http://localhost:5000/api/messages/conversation/OTHER_USER_ID \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

### Get All Conversations
```bash
curl -X GET http://localhost:5000/api/messages/conversations \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

### Get Unread Count
```bash
curl -X GET http://localhost:5000/api/messages/unread-count \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

## Admin Endpoints (Admin only)

### Get Platform Stats
```bash
curl -X GET http://localhost:5000/api/admin/stats \
  -H "Authorization: Bearer ADMIN_ACCESS_TOKEN"
```

### Get Pending Doctors
```bash
curl -X GET http://localhost:5000/api/admin/doctors/pending \
  -H "Authorization: Bearer ADMIN_ACCESS_TOKEN"
```

### Verify Doctor
```bash
curl -X PUT http://localhost:5000/api/admin/doctors/DOCTOR_ID/verify \
  -H "Authorization: Bearer ADMIN_ACCESS_TOKEN"
```

### Get All Users
```bash
curl -X GET http://localhost:5000/api/admin/users \
  -H "Authorization: Bearer ADMIN_ACCESS_TOKEN"
```

### Get All Doctors
```bash
curl -X GET http://localhost:5000/api/admin/doctors \
  -H "Authorization: Bearer ADMIN_ACCESS_TOKEN"
```

### Get Reported Posts
```bash
curl -X GET http://localhost:5000/api/admin/posts/reported \
  -H "Authorization: Bearer ADMIN_ACCESS_TOKEN"
```

### Delete Post
```bash
curl -X DELETE http://localhost:5000/api/admin/posts/POST_ID \
  -H "Authorization: Bearer ADMIN_ACCESS_TOKEN"
```

## Testing Workflow

### Complete User Journey Test

1. **Register a User**
   ```bash
   # Save the access_token from response
   ```

2. **Login**
   ```bash
   # Get fresh token
   ```

3. **Update Mood**
   ```bash
   # Track emotional state
   ```

4. **Create Community Post**
   ```bash
   # Share experience
   ```

5. **Get Doctors List**
   ```bash
   # Find therapist
   ```

6. **Book Appointment**
   ```bash
   # Schedule consultation
   ```

### Complete Doctor Journey Test

1. **Register Doctor**
   ```bash
   # Wait for admin verification
   ```

2. **Admin Verifies Doctor**
   ```bash
   # Use admin token
   ```

3. **Doctor Login**
   ```bash
   # Get doctor token
   ```

4. **Update Availability**
   ```bash
   # Set consultation hours
   ```

5. **View Appointments**
   ```bash
   # Check scheduled consultations
   ```

6. **Update Appointment Status**
   ```bash
   # Confirm or complete
   ```

## Postman Collection

Import this JSON into Postman for easy testing:

```json
{
  "info": {
    "name": "HeartHeal API",
    "schema": "https://schema.getpostman.com/json/collection/v2.1.0/collection.json"
  },
  "item": [
    {
      "name": "Auth",
      "item": [
        {
          "name": "Register User",
          "request": {
            "method": "POST",
            "header": [],
            "body": {
              "mode": "raw",
              "raw": "{\n  \"name\": \"Test User\",\n  \"email\": \"test@example.com\",\n  \"password\": \"password123\"\n}",
              "options": {
                "raw": {
                  "language": "json"
                }
              }
            },
            "url": {
              "raw": "http://localhost:5000/api/auth/register/user",
              "protocol": "http",
              "host": ["localhost"],
              "port": "5000",
              "path": ["api", "auth", "register", "user"]
            }
          }
        }
      ]
    }
  ]
}
```

## Common Response Codes

- `200` - Success
- `201` - Created
- `400` - Bad Request (validation error)
- `401` - Unauthorized (missing/invalid token)
- `403` - Forbidden (insufficient permissions)
- `404` - Not Found
- `500` - Internal Server Error

## Tips

1. **Save Tokens**: Store access tokens for reuse in testing
2. **Use Variables**: In Postman, create environment variables for base URL and tokens
3. **Test Order**: Test authentication first, then authenticated endpoints
4. **Check MongoDB**: Use MongoDB Compass to verify data changes
5. **Real-time Chat**: Test Socket.IO separately using socket.io-client

## Socket.IO Testing

Use the browser console or socket.io-client:

```javascript
const socket = io('http://localhost:5000');

socket.on('connect', () => {
  console.log('Connected');
  
  // Join chat room
  socket.emit('join_chat', { room: 'user1_user2' });
  
  // Send message
  socket.emit('send_message', {
    sender_id: 'USER_ID',
    receiver_id: 'OTHER_USER_ID',
    content: 'Hello!'
  });
});

socket.on('new_message', (data) => {
  console.log('New message:', data);
});
```

---

Happy Testing! 🧪✨
