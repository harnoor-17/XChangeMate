
from .db import get_db_connection

class TransactionModel:
    @staticmethod
    def add_transaction(user_id, from_currency, to_currency, amount, converted_amount, conversion_rate, fee_percent, fee_flat, fee_total):
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("""INSERT INTO transactions (user_id, from_currency, to_currency, amount, converted_amount, conversion_rate, fee_percent, fee_flat, fee_total)
                       VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)""", (user_id, from_currency, to_currency, amount, converted_amount, conversion_rate, fee_percent, fee_flat, fee_total))
        conn.commit()
        cursor.close()
        conn.close()

    @staticmethod
    def get_transactions_for_user(user_id):
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM transactions WHERE user_id=%s ORDER BY created_at DESC", (user_id,))
        rows = cursor.fetchall()
        cursor.close()
        conn.close()
        return rows
