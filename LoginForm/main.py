from tkinter import *
class LoginApp:
    def __init__(self,screen):
        self.master=screen
        self.master.title("Login Form")
        self.master.geometry("300x220")
        self.create_widgets()

    def create_widgets(self):
        Label(self.master,text="username",font=12).pack(pady=5)
        self.username=StringVar()
        Entry(self.master,textvariable=self.username,font=12).pack(pady=5)
        Label(self.master,text="password",font=12).pack(pady=5)
        self.password=StringVar()
        Entry(self.master,textvariable=self.password,font=12).pack(pady=5)
        Button(self.master,text="Enter",font=12,command=self.login).pack(pady=10)

    def login(self):
        username=self.username.get()
        password=self.password.get()
        if username == "sa" and password == "1234":
            self.show_message("Welcome")
        else:
            self.show_message("username or password incorrect")

    def show_message(self,message):
        Label(self.master, text=message,font=14).pack(pady=5)


if __name__=="__main__":
    screen=Tk()
    app=LoginApp(screen)
    screen.mainloop()