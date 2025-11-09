
import tkinter as tk
from tkinter import messagebox
from controllers.auth_controller import AuthController

class LoginView(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.master = master
        master.title('XchangeMate - Login')
        self.pack(padx=10, pady=10)
        tk.Label(self, text='Username:').pack()
        self.username = tk.Entry(self); self.username.pack()
        tk.Label(self, text='Password:').pack()
        self.password = tk.Entry(self, show='*'); self.password.pack()
        tk.Button(self, text='Login', command=self.do_login).pack(pady=5)
        tk.Button(self, text='Register', command=self.open_register).pack()

    def do_login(self):
        u = self.username.get().strip()
        p = self.password.get().strip()
        ok, res = AuthController.login(u, p)
        if ok:
            token = res
            messagebox.showinfo('Success', 'Login successful')
            self.destroy()
            from views.main_view import MainView
            MainView(self.master, token)
        else:
            messagebox.showerror('Error', res)

    def open_register(self):
        self.destroy()
        from views.register_view import RegisterView
        RegisterView(self.master)
