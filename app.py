from flask import Flask, render_template, send_from_directory
from flask_cors import CORS
from flask_socketio import SocketIO, emit, join_room, leave_room
from flask_jwt_extended import JWTManager
from pymongo import MongoClient
from config import Config
from models import User, Doctor, Appointment, Message, Post, Journal, Achievement, GroupSession, VideoConsultation, Book, Music
from routes import (
    init_auth_routes,
    init_user_routes,
    init_doctor_routes,
    init_appointment_routes,
    init_community_routes,
    init_message_routes,
    init_admin_routes
)
from routes.journal_routes import init_journal_routes
from routes.achievement_routes import init_achievement_routes
from routes.ai_chatbot_routes import init_chatbot_routes
from routes.group_session_routes import init_group_session_routes
from routes.spotify_routes import init_spotify_routes
from routes.video_routes import init_video_routes
from routes.book_routes import init_book_routes
from routes.music_routes import init_music_routes
import os

# Initialize Flask app
app = Flask(__name__)
app.config.from_object(Config)

# Initialize extensions
CORS(app)
jwt = JWTManager(app)
socketio = SocketIO(app, cors_allowed_origins="*")

# Initialize MongoDB
client = MongoClient(app.config['MONGODB_URI'])
db = client[app.config['DATABASE_NAME']]

# Initialize models
user_model = User(db)
doctor_model = Doctor(db)
appointment_model = Appointment(db)
message_model = Message(db)
post_model = Post(db)
journal_model = Journal(db)
achievement_model = Achievement(db)
group_session_model = GroupSession(db)
video_consultation_model = VideoConsultation(db)
book_model = Book(db)
music_model = Music(db)

# Register blueprints
app.register_blueprint(init_auth_routes(user_model, doctor_model), url_prefix='/api/auth')
app.register_blueprint(init_user_routes(user_model, post_model), url_prefix='/api/user')
app.register_blueprint(init_doctor_routes(doctor_model, appointment_model, user_model), url_prefix='/api/doctor')
app.register_blueprint(init_appointment_routes(appointment_model, doctor_model, user_model), url_prefix='/api/appointments')
app.register_blueprint(init_community_routes(post_model, user_model), url_prefix='/api/community')
app.register_blueprint(init_message_routes(message_model, user_model, doctor_model), url_prefix='/api/messages')
app.register_blueprint(init_admin_routes(user_model, doctor_model, post_model), url_prefix='/api/admin')

# Register new feature blueprints
app.register_blueprint(init_journal_routes(journal_model, achievement_model), url_prefix='/api/journal')
app.register_blueprint(init_achievement_routes(achievement_model), url_prefix='/api/achievements')
app.register_blueprint(init_chatbot_routes(achievement_model), url_prefix='/api/ai')
app.register_blueprint(init_group_session_routes(group_session_model, doctor_model, user_model, achievement_model), url_prefix='/api/group-sessions')
app.register_blueprint(init_spotify_routes(), url_prefix='/api/spotify')
app.register_blueprint(init_video_routes(video_consultation_model, appointment_model), url_prefix='/api/video')
app.register_blueprint(init_book_routes(book_model), url_prefix='/api/books')
app.register_blueprint(init_music_routes(music_model), url_prefix='/api/music')

# Socket.IO event handlers
@socketio.on('connect')
def handle_connect():
    print('Client connected')
    emit('connected', {'message': 'Connected to HeartHeal server'})

@socketio.on('disconnect')
def handle_disconnect():
    print('Client disconnected')

@socketio.on('join_chat')
def handle_join_chat(data):
    """Join a chat room"""
    room = data.get('room')
    if room:
        join_room(room)
        emit('joined_room', {'room': room}, room=room)

@socketio.on('leave_chat')
def handle_leave_chat(data):
    """Leave a chat room"""
    room = data.get('room')
    if room:
        leave_room(room)
        emit('left_room', {'room': room}, room=room)

@socketio.on('send_message')
def handle_send_message(data):
    """Handle real-time message sending"""
    sender_id = data.get('sender_id')
    receiver_id = data.get('receiver_id')
    content = data.get('content')
    
    if all([sender_id, receiver_id, content]):
        # Save message to database
        message = message_model.send_message(sender_id, receiver_id, content)
        
        # Create room ID (consistent for both users)
        room = '_'.join(sorted([sender_id, receiver_id]))
        
        # Emit to room
        emit('new_message', {
            'id': str(message['_id']),
            'sender_id': str(message['sender_id']),
            'receiver_id': str(message['receiver_id']),
            'content': message['content'],
            'created_at': message['created_at'].isoformat()
        }, room=room)

@socketio.on('typing')
def handle_typing(data):
    """Handle typing indicator"""
    room = data.get('room')
    user_id = data.get('user_id')
    
    if room and user_id:
        emit('user_typing', {'user_id': user_id}, room=room, include_self=False)

# Serve static files
@app.route('/static/<path:filename>')
def serve_static(filename):
    return send_from_directory('static', filename)

# Routes for HTML pages
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/login')
def login():
    return render_template('login.html')

@app.route('/register')
def register():
    return render_template('register.html')

@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

@app.route('/doctor-dashboard')
def doctor_dashboard():
    return render_template('doctor_dashboard.html')

@app.route('/admin-dashboard')
def admin_dashboard():
    return render_template('admin_dashboard.html')

@app.route('/community')
def community():
    return render_template('community.html')

@app.route('/chat')
def chat():
    return render_template('chat.html')

@app.route('/resources')
def resources():
    return render_template('resources.html')

@app.route('/journal')
def journal():
    return render_template('journal.html')

@app.route('/achievements')
def achievements():
    return render_template('achievements.html')

@app.route('/ai-chatbot')
def ai_chatbot():
    return render_template('ai_chatbot.html')

@app.route('/group-sessions')
def group_sessions():
    return render_template('group_sessions.html')

@app.route('/games')
def games():
    return render_template('games.html')

@app.route('/music')
def music():
    return render_template('music.html')

@app.route('/books')
def books():
    return render_template('books.html')

# Health check endpoint
@app.route('/health')
def health():
    return {'status': 'healthy', 'service': 'HeartHeal API'}, 200

if __name__ == '__main__':
    # Create admin user if not exists
    admin_email = 'admin@heartheal.com'
    if not user_model.get_user_by_email(admin_email):
        user_model.create_user(
            name='Admin',
            email='hari@gmail.com',
            password='9346',
            role='admin'
        )
        print('Admin user created: admi@n@heartheal.com / admin123')
    
    # Run the app with SocketIO
    socketio.run(
        app,
        host=app.config['HOST'],
        port=app.config['PORT'],
        debug=app.config['DEBUG']
    )
