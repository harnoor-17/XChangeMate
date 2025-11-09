
import bcrypt
from models.user_model import UserModel
from models.session_model import SessionModel

class AuthController:
    @staticmethod
    def register(username, password):
        if not username or not password:
            return False, "Username and password required."
        existing = UserModel.get_by_username(username)
        if existing:
            return False, "Username already exists."
        hashed = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())
        UserModel.create_user(username, hashed.decode('utf-8'))
        return True, "Registered successfully."

    @staticmethod
    def login(username, password):
        user = UserModel.get_by_username(username)
        if not user:
            return False, "User not found."
        stored = user.get('password_hash')
        if not stored:
            return False, "Invalid user record."
        if bcrypt.checkpw(password.encode('utf-8'), stored.encode('utf-8')):
            token = SessionModel.create_session(user['id'])
            return True, token
        return False, "Invalid password."
