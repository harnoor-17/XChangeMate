
import tkinter as tk
from models.session_model import SessionModel
from models.transaction_model import TransactionModel

class HistoryView(tk.Toplevel):
    def __init__(self, master, token):
        super().__init__(master)
        self.title('Transaction History')
        user_id = SessionModel.get_user_id(token)
        if not user_id:
            tk.Label(self, text='Invalid session').pack()
            return
        rows = TransactionModel.get_transactions_for_user(user_id)
        if not rows:
            tk.Label(self, text='No transactions').pack()
            return
        text = tk.Text(self, width=100); text.pack(padx=10,pady=10)
        for r in rows:
            text.insert(tk.END, f"{r.get('created_at')}: {r.get('amount')} {r.get('from_currency')} -> {r.get('converted_amount')} {r.get('to_currency')}, Fee: {r.get('fee_total')}\n")
        text.config(state=tk.DISABLED)
