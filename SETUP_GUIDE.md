# HeartHeal - Setup Guide 🚀

## Prerequisites

Before you begin, ensure you have the following installed:
- Python 3.8 or higher
- MongoDB (local installation or MongoDB Atlas account)
- pip (Python package manager)

## Installation Steps

### 1. Install MongoDB

**Option A: Local Installation**
- Download MongoDB Community Server from https://www.mongodb.com/try/download/community
- Install and start MongoDB service
- Default connection: `mongodb://localhost:27017/`

**Option B: MongoDB Atlas (Cloud)**
- Create free account at https://www.mongodb.com/cloud/atlas
- Create a cluster
- Get your connection string
- Whitelist your IP address

### 2. Clone/Navigate to Project

```bash
cd "c:\Users\HAREESH\OneDrive\Documents\PROMPTON PROTOTYPE\HeartHeal"
```

### 3. Create Virtual Environment (Recommended)

```bash
python -m venv venv
```

Activate virtual environment:
- Windows: `venv\Scripts\activate`
- Mac/Linux: `source venv/bin/activate`

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file in the project root:

```bash
copy .env.example .env
```

Edit `.env` file with your settings:

```env
MONGODB_URI=mongodb://localhost:27017/
DATABASE_NAME=heartheal
JWT_SECRET_KEY=your-super-secret-key-change-this
FLASK_ENV=development
FLASK_DEBUG=True
PORT=5000
```

**Important:** Change `JWT_SECRET_KEY` to a random secure string in production!

### 6. Run the Application

```bash
python app.py
```

The application will:
- Start on `http://localhost:5000`
- Create an admin user automatically:
  - Email: `admin@heartheal.com`
  - Password: `admin123`

### 7. Access the Application

Open your browser and navigate to:
- **Landing Page**: http://localhost:5000
- **Login**: http://localhost:5000/login
- **Register**: http://localhost:5000/register

## Default Accounts

### Admin Account
- Email: `admin@heartheal.com`
- Password: `admin123`
- Access: Admin Dashboard

**⚠️ IMPORTANT:** Change the admin password immediately after first login!

## Project Structure

```
HeartHeal/
├── app.py                      # Main Flask application
├── config.py                   # Configuration settings
├── requirements.txt            # Python dependencies
├── .env                        # Environment variables (create this)
├── .env.example               # Environment template
├── models/                    # Database models
│   ├── __init__.py
│   ├── user.py               # User model
│   ├── doctor.py             # Doctor model
│   ├── appointment.py        # Appointment model
│   ├── message.py            # Message model
│   └── post.py               # Post model
├── routes/                    # API routes
│   ├── __init__.py
│   ├── auth_routes.py        # Authentication
│   ├── user_routes.py        # User endpoints
│   ├── doctor_routes.py      # Doctor endpoints
│   ├── appointment_routes.py # Appointments
│   ├── community_routes.py   # Community posts
│   ├── message_routes.py     # Messaging
│   └── admin_routes.py       # Admin panel
├── static/                    # Static files
│   ├── css/
│   │   └── style.css         # Main stylesheet
│   └── js/
│       ├── app.js            # Core JavaScript
│       ├── dashboard.js      # User dashboard
│       ├── community.js      # Community page
│       ├── chat.js           # Chat functionality
│       ├── doctor_dashboard.js
│       ├── admin_dashboard.js
│       └── register.js
├── templates/                 # HTML templates
│   ├── index.html            # Landing page
│   ├── login.html            # Login page
│   ├── register.html         # Registration
│   ├── dashboard.html        # User dashboard
│   ├── community.html        # Community
│   ├── chat.html             # Messaging
│   ├── doctor_dashboard.html # Doctor portal
│   ├── admin_dashboard.html  # Admin panel
│   └── resources.html        # Resources
└── utils/                     # Utility functions
    ├── __init__.py
    └── auth.py               # Auth helpers
```

## API Endpoints

### Authentication
- `POST /api/auth/register/user` - Register new user
- `POST /api/auth/register/doctor` - Register new doctor
- `POST /api/auth/login/user` - User login
- `POST /api/auth/login/doctor` - Doctor login

### User
- `GET /api/user/profile` - Get user profile
- `POST /api/user/mood` - Update mood
- `POST /api/user/healing-progress` - Update progress
- `GET /api/user/dashboard` - Get dashboard data

### Doctor
- `GET /api/doctor/list` - Get verified doctors
- `GET /api/doctor/profile` - Get doctor profile
- `POST /api/doctor/availability` - Update availability
- `GET /api/doctor/appointments` - Get appointments
- `PUT /api/doctor/appointments/:id/status` - Update appointment

### Appointments
- `POST /api/appointments/book` - Book appointment
- `GET /api/appointments/my-appointments` - Get user appointments
- `PUT /api/appointments/:id/cancel` - Cancel appointment

### Community
- `GET /api/community/posts` - Get posts
- `POST /api/community/posts` - Create post
- `POST /api/community/posts/:id/like` - Like post
- `POST /api/community/posts/:id/comment` - Add comment
- `POST /api/community/posts/:id/report` - Report post

### Messages
- `POST /api/messages/send` - Send message
- `GET /api/messages/conversation/:userId` - Get conversation
- `GET /api/messages/conversations` - Get all conversations
- `GET /api/messages/unread-count` - Get unread count

### Admin
- `GET /api/admin/doctors/pending` - Get pending doctors
- `PUT /api/admin/doctors/:id/verify` - Verify doctor
- `GET /api/admin/users` - Get all users
- `GET /api/admin/doctors` - Get all doctors
- `GET /api/admin/posts/reported` - Get reported posts
- `DELETE /api/admin/posts/:id` - Delete post
- `GET /api/admin/stats` - Get platform stats

## Features

### 👤 User Features
- Anonymous community discussions
- Mood tracking & healing progress
- Book consultations with therapists
- Private messaging
- Access healing resources

### 🩺 Doctor Features
- Manage consultation appointments
- Secure patient messaging
- Update availability
- View consultation history

### 🧠 Admin Features
- Verify doctor registrations
- Manage users and content
- View platform analytics
- Moderate reported posts

### 💬 Real-time Chat
- Socket.IO powered messaging
- Typing indicators
- Message history
- Unread message counts

## Troubleshooting

### MongoDB Connection Issues
- Ensure MongoDB is running: `mongod --version`
- Check connection string in `.env`
- For Atlas: Verify IP whitelist and credentials

### Port Already in Use
- Change PORT in `.env` to different value (e.g., 5001)
- Or kill process using port 5000

### Module Not Found Errors
- Ensure virtual environment is activated
- Reinstall dependencies: `pip install -r requirements.txt`

### JWT Token Issues
- Clear browser localStorage
- Ensure JWT_SECRET_KEY is set in `.env`

## Production Deployment

### Security Checklist
- [ ] Change JWT_SECRET_KEY to strong random string
- [ ] Change admin password
- [ ] Set FLASK_ENV=production
- [ ] Set FLASK_DEBUG=False
- [ ] Use HTTPS
- [ ] Enable MongoDB authentication
- [ ] Set up proper CORS origins
- [ ] Use environment variables for sensitive data

### Deployment Options
- **Heroku**: Use Procfile with gunicorn
- **Railway**: Connect GitHub repo
- **Render**: Deploy with MongoDB Atlas
- **DigitalOcean**: Use App Platform or Droplet

## Support

For issues or questions:
- Check the README.md
- Review API documentation
- Contact: support@heartheal.com

## License

MIT License - See LICENSE file for details

---

**Made with ❤️ for healing hearts**
