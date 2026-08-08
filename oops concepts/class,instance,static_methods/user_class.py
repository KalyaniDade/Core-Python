class User:
    pass_len=8
    total_users=90
    app_name="KD"
    def __init__(self,username,password,email):
        self.login_status = False
        self.username=username
        self.password=password
        self.email=email
        User.total_users+=1
    def login(self):
        p=input("Enter Password: ")
        if self.password==p:
            self.login_status=True
            return "Login Successful"
        else:
            return "Invalid Password"
    def logout(self):
        self.login_status=False
        return "Logged Out Successfully"
    @staticmethod
    def change(password,new):
        new=input("Enter your current Password: ")
        if new==password:
            password=new
            print("Password Updated successfully")
        else:
            print("Password does not match")
    def display_profile(self):
        print("Username: ",self.username)
        print("Email: ",self.email)
        print("Login Status: ",self.login_status)
    @classmethod
    def change_pass_len(cls,new_len):
        cls.pass_len=new_len
    @staticmethod
    def validate(password):
        return password>=User.pass_len
u1=User("x","t%65789ju","x@gmail.com")
u2=User("y","tyuikjhb76t&","y@gmail.com")
u3=User("z","iuyg&^98","z@gmail.com")
print(f"-------{User.app_name}-------")
print(u1.login())
print(u2.login())
u1.change("t%65789ju","kalyani%123")
print(u1.logout())
u1.display_profile()
u2.display_profile()
u3.display_profile()
User.change_pass_len(6)
print(User.total_users)