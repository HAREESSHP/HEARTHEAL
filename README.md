# HeartHeal ❤️‍🩹

A compassionate platform connecting people going through breakups with emotional support, community, and certified therapists.

## Features

### 👤 User Portal
- Anonymous community discussions
- Healing tracker & mood monitoring
- Book consultations with certified therapists
- Access recovery resources & articles
- Private messaging with consent

### 🩺 Doctor/Therapist Portal
- Manage consultation appointments
- Secure patient messaging
- Professional profile management
- Availability scheduling

### 🧠 Admin Panel
- Doctor verification & approval
- Content moderation
- User management
- Platform analytics

## Tech Stack

- **Frontend**: HTML, CSS, JavaScript (Vanilla)
- **Backend**: Python Flask + Flask-SocketIO
- **Database**: MongoDB
- **Authentication**: JWT (Flask-JWT-Extended)
- **Real-time Chat**: Socket.IO

## Installation

1. Clone the repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Set up MongoDB (local or Atlas)

4. Create `.env` file from `.env.example`:
   ```bash
   cp .env.example .env
   ```

5. Update `.env` with your MongoDB URI and JWT secret

6. Run the application:
   ```bash
   python app.py
   ```

7. Open browser at `http://localhost:5000`

## Project Structure

```
HeartHeal/
├── app.py                 # Main Flask application
├── config.py              # Configuration settings
├── requirements.txt       # Python dependencies
├── models/               # Database models
├── routes/               # API routes
├── static/               # CSS, JS, images
├── templates/            # HTML templates
└── utils/                # Helper functions
```

## Design Theme

- **Colors**: Soft pink (#FFB6C1), Navy blue (#1e3a8a), White (#ffffff)
- **Fonts**: Poppins, Nunito
- **Style**: Calming, trustworthy, modern

## Future Enhancements

- AI chatbot for emotional support
- Video consultation integration
- Sentiment analysis
- Spotify playlist integration
- Group voice sessions
- Daily journal with analytics

## License

MIT License

## Support

For support, email support@heartheal.com or join our community discussions.
