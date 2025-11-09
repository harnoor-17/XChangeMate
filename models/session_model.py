
import secrets
from datetime import datetime, timedelta
from .db import get_db_connection

class SessionModel:
    @staticmethod
    def create_session(user_id, hours_valid=2):
        token = secrets.token_urlsafe(32)
        expires = datetime.now() + timedelta(hours=hours_valid)
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO sessions (user_id, token, expires_at) VALUES (%s,%s,%s)", (user_id, token, expires))
        conn.commit()
        cursor.close()
        conn.close()
        return token

    @staticmethod
    def get_user_id(token):
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT user_id, expires_at FROM sessions WHERE token=%s", (token,))
        row = cursor.fetchone()
        cursor.close()
        conn.close()
        if not row:
            return None
        expires = row.get('expires_at')
        if expires and expires < datetime.now():
            return None
        return row.get('user_id')

    @staticmethod
    def delete_session(token):
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM sessions WHERE token=%s", (token,))
        conn.commit()
        cursor.close()
        conn.close()
