
import tkinter as tk
from tkinter import messagebox
from controllers.conversion_controller import ConversionController

class MainView(tk.Frame):
    def __init__(self, master, token):
        super().__init__(master)
        self.master = master
        self.token = token
        master.title('XchangeMate - Converter')
        self.pack(padx=10, pady=10)
        tk.Label(self, text='From (e.g., USD):').pack()
        self.from_cur = tk.Entry(self); self.from_cur.pack()
        tk.Label(self, text='To (e.g., EUR):').pack()
        self.to_cur = tk.Entry(self); self.to_cur.pack()
        tk.Label(self, text='Amount:').pack()
        self.amount = tk.Entry(self); self.amount.pack()
        tk.Button(self, text='Convert', command=self.do_convert).pack(pady=5)
        tk.Button(self, text='History', command=self.open_history).pack()
        self.result = tk.Label(self, text=''); self.result.pack(pady=10)

    def do_convert(self):
        fromc = self.from_cur.get().strip().upper()
        toc = self.to_cur.get().strip().upper()
        try:
            amt = float(self.amount.get().strip())
        except:
            messagebox.showerror('Error','Enter numeric amount')
            return
        ok,res = ConversionController.convert(self.token, fromc, toc, amt)
        if ok:
            self.result.config(text=f"Converted: {res['converted']} {toc}\nFee: {res['fee_total']} {toc}\nFinal: {res['final']} {toc}\nRate: {res['rate']}")
        else:
            messagebox.showerror('Error', res)

    def open_history(self):
        from views.history_view import HistoryView
        HistoryView(self.master, self.token)
