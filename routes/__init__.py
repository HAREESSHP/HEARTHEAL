from .auth_routes import init_auth_routes
from .user_routes import init_user_routes
from .doctor_routes import init_doctor_routes
from .appointment_routes import init_appointment_routes
from .community_routes import init_community_routes
from .message_routes import init_message_routes
from .admin_routes import init_admin_routes

__all__ = [
    'init_auth_routes',
    'init_user_routes',
    'init_doctor_routes',
    'init_appointment_routes',
    'init_community_routes',
    'init_message_routes',
    'init_admin_routes'
]
