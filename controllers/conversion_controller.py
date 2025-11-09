
import requests
from models.session_model import SessionModel
from models.transaction_model import TransactionModel

API_URL = "https://api.exchangerate.host/convert"

class ConversionController:
    @staticmethod
    def convert(token, from_cur, to_cur, amount):
        user_id = SessionModel.get_user_id(token)
        if not user_id:
            return False, "Session invalid or expired."
        try:
            params = {'from': from_cur, 'to': to_cur, 'amount': amount}
            resp = requests.get(API_URL, params=params, timeout=10)
            data = resp.json()
            converted = data.get('result')
            if converted is None:
                return False, "Conversion failed."
            fee_percent = round(0.02 * converted, 4)
            fee_flat = 1.0
            fee_total = round(fee_percent + fee_flat, 4)
            final = round(converted - fee_total, 4)
            conversion_rate = round((converted / amount) if amount else 0, 8)
            TransactionModel.add_transaction(user_id, from_cur, to_cur, amount, converted, conversion_rate, fee_percent, fee_flat, fee_total)
            return True, {'converted': converted, 'fee_total': fee_total, 'final': final, 'rate': conversion_rate}
        except Exception as e:
            return False, f'API error: {e}'
