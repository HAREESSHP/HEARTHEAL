# HeartHeal - Developer Quick Reference 👨‍💻

## Quick Start Commands

```bash
# Setup
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env

# Run
python app.py

# Or use the batch file
start.bat
```

## Common Development Tasks

### Adding a New API Endpoint

1. **Create route in appropriate file** (`routes/`)
```python
@blueprint.route('/new-endpoint', methods=['POST'])
@token_required
def new_endpoint():
    data = request.get_json()
    # Your logic here
    return jsonify({'message': 'Success'}), 200
```

2. **Register blueprint** (if new file)
```python
# In app.py
from routes.new_routes import init_new_routes
app.register_blueprint(init_new_routes(models), url_prefix='/api/new')
```

### Adding a New Database Model

1. **Create model file** (`models/new_model.py`)
```python
from datetime import datetime
from bson import ObjectId

class NewModel:
    def __init__(self, db):
        self.collection = db.new_collection
    
    def create(self, data):
        result = self.collection.insert_one(data)
        return result.inserted_id
```

2. **Export in `models/__init__.py`**
```python
from .new_model import NewModel
__all__ = ['User', 'Doctor', 'NewModel']
```

### Adding a New Frontend Page

1. **Create HTML template** (`templates/new_page.html`)
```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>New Page - HeartHeal</title>
    <link rel="stylesheet" href="/static/css/style.css">
</head>
<body>
    <!-- Your content -->
    <script src="/static/js/app.js"></script>
    <script src="/static/js/new_page.js"></script>
</body>
</html>
```

2. **Create JavaScript file** (`static/js/new_page.js`)
```javascript
if (!HeartHeal.requireAuth()) {
    throw new Error('Not authenticated');
}

// Your page logic
```

3. **Add route in `app.py`**
```python
@app.route('/new-page')
def new_page():
    return render_template('new_page.html')
```

## Code Patterns

### API Request Pattern
```javascript
async function fetchData() {
    try {
        const data = await HeartHeal.apiRequest('/endpoint', {
            method: 'POST',
            body: JSON.stringify({ key: 'value' })
        });
        HeartHeal.showSuccess('Success!');
    } catch (error) {
        HeartHeal.showError(error.message);
    }
}
```

### Protected Route Pattern
```python
@blueprint.route('/protected', methods=['GET'])
@token_required
def protected_route():
    user_id = get_current_user_id()
    # Your logic
    return jsonify({'data': 'value'}), 200
```

### Role-Based Route Pattern
```python
@blueprint.route('/admin-only', methods=['GET'])
@role_required('admin')
def admin_route():
    # Only admins can access
    return jsonify({'data': 'value'}), 200
```

### Database Query Pattern
```python
# Find one
user = user_model.get_user_by_id(user_id)

# Find many
users = user_model.collection.find({'role': 'user'})

# Update
user_model.collection.update_one(
    {'_id': ObjectId(user_id)},
    {'$set': {'field': 'value'}}
)

# Delete
user_model.collection.delete_one({'_id': ObjectId(user_id)})
```

## Environment Variables

```env
# Required
MONGODB_URI=mongodb://localhost:27017/
DATABASE_NAME=heartheal
JWT_SECRET_KEY=your-secret-key

# Optional
FLASK_ENV=development
FLASK_DEBUG=True
PORT=5000
```

## File Structure Reference

```
HeartHeal/
├── app.py                    # Main application entry
├── config.py                 # Configuration
├── requirements.txt          # Dependencies
├── .env                      # Environment variables
│
├── models/                   # Database models
│   ├── __init__.py
│   ├── user.py
│   ├── doctor.py
│   ├── appointment.py
│   ├── message.py
│   └── post.py
│
├── routes/                   # API routes
│   ├── __init__.py
│   ├── auth_routes.py
│   ├── user_routes.py
│   ├── doctor_routes.py
│   ├── appointment_routes.py
│   ├── community_routes.py
│   ├── message_routes.py
│   └── admin_routes.py
│
├── utils/                    # Utilities
│   ├── __init__.py
│   └── auth.py
│
├── static/                   # Static files
│   ├── css/
│   │   └── style.css
│   └── js/
│       ├── app.js
│       ├── dashboard.js
│       ├── community.js
│       ├── chat.js
│       ├── doctor_dashboard.js
│       ├── admin_dashboard.js
│       └── register.js
│
└── templates/                # HTML templates
    ├── index.html
    ├── login.html
    ├── register.html
    ├── dashboard.html
    ├── community.html
    ├── chat.html
    ├── doctor_dashboard.html
    ├── admin_dashboard.html
    └── resources.html
```

## Common Issues & Solutions

### Issue: MongoDB Connection Failed
```bash
# Solution 1: Check if MongoDB is running
mongod --version

# Solution 2: Verify connection string in .env
MONGODB_URI=mongodb://localhost:27017/

# Solution 3: For Atlas, check IP whitelist
```

### Issue: JWT Token Invalid
```javascript
// Solution: Clear localStorage and login again
localStorage.clear();
window.location.href = '/login';
```

### Issue: Port Already in Use
```bash
# Solution: Change port in .env
PORT=5001

# Or kill the process (Windows)
netstat -ano | findstr :5000
taskkill /PID <PID> /F
```

### Issue: Module Not Found
```bash
# Solution: Reinstall dependencies
pip install -r requirements.txt
```

## Testing Checklist

### Before Committing
- [ ] Code runs without errors
- [ ] All imports are correct
- [ ] Environment variables are documented
- [ ] No sensitive data in code
- [ ] Comments added for complex logic
- [ ] Console.log statements removed

### Before Deploying
- [ ] .env file configured
- [ ] MongoDB connection tested
- [ ] JWT secret changed
- [ ] Admin password changed
- [ ] CORS configured properly
- [ ] Error handling in place
- [ ] HTTPS enabled (production)

## Useful Commands

### MongoDB
```bash
# Connect to MongoDB
mongo

# Show databases
show dbs

# Use database
use heartheal

# Show collections
show collections

# Find documents
db.users.find()

# Count documents
db.users.count()

# Drop collection
db.collection.drop()
```

### Python/Flask
```bash
# Install package
pip install package-name

# Freeze requirements
pip freeze > requirements.txt

# Run with debug
FLASK_DEBUG=True python app.py

# Check Python version
python --version
```

### Git
```bash
# Initialize repo
git init

# Add files
git add .

# Commit
git commit -m "message"

# Push
git push origin main
```

## API Response Formats

### Success Response
```json
{
  "message": "Operation successful",
  "data": { }
}
```

### Error Response
```json
{
  "error": "Error message"
}
```

### List Response
```json
{
  "items": [],
  "total": 10,
  "page": 1
}
```

## CSS Utility Classes

```css
/* Spacing */
.mt-1, .mt-2, .mt-3, .mt-4
.mb-1, .mb-2, .mb-3, .mb-4
.p-1, .p-2, .p-3, .p-4

/* Layout */
.flex, .flex-col
.items-center, .justify-center, .justify-between
.gap-1, .gap-2, .gap-3

/* Text */
.text-center, .text-left, .text-right

/* Display */
.hidden
```

## JavaScript Helpers

```javascript
// Available globally via HeartHeal object
HeartHeal.apiRequest(endpoint, options)
HeartHeal.getToken()
HeartHeal.setToken(token)
HeartHeal.getUserData()
HeartHeal.isAuthenticated()
HeartHeal.requireAuth()
HeartHeal.showSuccess(message)
HeartHeal.showError(message)
HeartHeal.formatDate(dateString)
HeartHeal.formatRelativeTime(dateString)
HeartHeal.openModal(modalId)
HeartHeal.closeModal(modalId)
HeartHeal.logout()
```

## Socket.IO Events

### Client → Server
```javascript
socket.emit('join_chat', { room: 'room_id' })
socket.emit('send_message', { sender_id, receiver_id, content })
socket.emit('typing', { room, user_id })
```

### Server → Client
```javascript
socket.on('connected', (data) => {})
socket.on('new_message', (data) => {})
socket.on('user_typing', (data) => {})
```

## Database Indexes (Recommended)

```javascript
// In MongoDB shell
db.users.createIndex({ "email": 1 }, { unique: true })
db.doctors.createIndex({ "email": 1 }, { unique: true })
db.appointments.createIndex({ "user_id": 1 })
db.appointments.createIndex({ "doctor_id": 1 })
db.appointments.createIndex({ "scheduled_time": 1 })
db.messages.createIndex({ "sender_id": 1 })
db.messages.createIndex({ "receiver_id": 1 })
db.messages.createIndex({ "created_at": -1 })
db.posts.createIndex({ "category": 1 })
db.posts.createIndex({ "is_reported": 1 })
db.posts.createIndex({ "created_at": -1 })
```

## Performance Tips

1. **Database Queries**
   - Use indexes for frequently queried fields
   - Limit results with `.limit()`
   - Use pagination for large datasets

2. **Frontend**
   - Minimize DOM manipulation
   - Use event delegation
   - Lazy load images
   - Cache API responses when appropriate

3. **Backend**
   - Use connection pooling
   - Implement caching (Redis)
   - Compress responses
   - Use async operations

## Security Best Practices

1. **Never commit**
   - `.env` file
   - API keys
   - Passwords
   - JWT secrets

2. **Always validate**
   - User input
   - File uploads
   - API parameters
   - Token expiration

3. **Use HTTPS in production**
4. **Implement rate limiting**
5. **Sanitize user content**
6. **Keep dependencies updated**

## Debugging Tips

### Backend Debugging
```python
# Add print statements
print(f"Debug: {variable}")

# Use Flask debug mode
app.run(debug=True)

# Check logs
# Look for error messages in console
```

### Frontend Debugging
```javascript
// Console logging
console.log('Debug:', variable)

// Check network tab
// Inspect API requests/responses

// Check localStorage
console.log(localStorage.getItem('access_token'))
```

## Resources

- **Flask Docs**: https://flask.palletsprojects.com/
- **MongoDB Docs**: https://docs.mongodb.com/
- **Socket.IO Docs**: https://socket.io/docs/
- **JWT.io**: https://jwt.io/

## Getting Help

1. Check documentation files
2. Review error messages carefully
3. Search Stack Overflow
4. Check GitHub issues
5. Contact team lead

---

**Happy Coding! 🚀**
