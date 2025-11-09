
import tkinter as tk
from tkinter import messagebox
from controllers.auth_controller import AuthController

class RegisterView(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.master = master
        master.title('XchangeMate - Register')
        self.pack(padx=10, pady=10)
        tk.Label(self, text='Choose username:').pack()
        self.username = tk.Entry(self); self.username.pack()
        tk.Label(self, text='Choose password:').pack()
        self.password = tk.Entry(self, show='*'); self.password.pack()
        tk.Button(self, text='Register', command=self.do_register).pack(pady=5)
        tk.Button(self, text='Back', command=self.go_back).pack()

    def do_register(self):
        u = self.username.get().strip(); p = self.password.get().strip()
        ok, res = AuthController.register(u, p)
        if ok:
            messagebox.showinfo('Registered', res)
            self.destroy()
            from views.login_view import LoginView
            LoginView(self.master)
        else:
            messagebox.showerror('Error', res)

    def go_back(self):
        self.destroy()
        from views.login_view import LoginView
        LoginView(self.master)
