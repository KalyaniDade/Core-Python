class Gmail:
    def __init__(self,name,email,password):
        self.name=name
        self.email=email
        self.password=password
        self.logged=False
        self.inbx=[]
        self.sen=[]
    @classmethod
    def signup(cls):
        while True:
            n=input("Enter Your Name: ")
            if cls.validate_name(n):
                break
            else:
                print("Invalid Username")
        while True:
            e=input("enter your email:")
            if cls.validate_email(e):
                break
            else:
                print("Invalid Email")
        while True:
            p=input("enter password:")
            if cls.validate_password(p):
                break
            else:
                print("Invalid Password")
        # if cls.validate_email(e) and cls.validate_password(p) and cls.validate_name(n):

        return cls(n,e,p)
        # else:
        #     print("Invalid Credentials")
        #     return None
    def login(self):
        if self.logged:
            print("Already logged in")
        else:
            email=input("enter Email:")
            password=input("enter password:")

            if email==self.email and password==self.password:
                self.logged=True
                print("logged in successfully")
            else:
                print("invalid details")

    def logout(self):
        if self.logged:
            self.logged=False
            print("logged out successfully")
        else:
            print("Already logged out")
    def compose(self,user):
        if self.logged:
            subject=input("enter subject:")
            message=input("enter message:")
            mail={
                "sender":self.email,
                "subject":subject,
                "message":message,
                "receiver":user.email
            }
            self.sen.append(mail)
            user.inbx.append(mail)
            print("mail sent successfully")
        else:
            print("login first")
    def inbox(self):
        if self.logged:
            print("Inbox")
            for number,i in enumerate(self.inbx,start=1):
                print(f"{number}.Sender: {i['sender']}")
                print(f"   Subject: {i['subject']}")
                print(f"   Message: {i['message']}")
        else:
            print("login first")
    def sent(self):
        if self.logged:
            print("sent mails")
            for number,i in enumerate(self.sen,start=1):
                print(f"{number}.To: {i['receiver']}")
                print(f"   Subject: {i['subject']}")
                print(f"   Message: {i['message']}")
        else:
            print("login first")
    def delete(self):
        if self.logged:
            m=int(input("Enter mail number to delete 1 or 2."))
            if 0<m<=len(self.inbx):
                self.inbx.pop(m-1)
                print("Mail deleted successfully")
            else:
                print("Invalid mail number")
        else:
            print("login first")
    def profile(self):
        print(f"{self.name} Profile")
        print(f"Name:{self.name}")
        print(f"Email:{self.email}")
        print(f"Inbox:{len(self.inbx)}")
        print(f"Sent:{len(self.sen)}")
    @staticmethod
    def validate_name(name):
        return len(name)>=3
    @staticmethod
    def validate_email(email):
        return "@" in email and "." in email
    @staticmethod
    def validate_password(password):
        spec="@#$%^&*!()_+"
        upper=False
        digit=False
        special=False
        if len(password)>=8:
            for i in password:
                if i.isupper():
                    upper=True
                if i.isdigit():
                    digit=True
                if i in spec:
                    special=True
            if upper and digit and special:
                return True
            return False
        else:
            print("Password Must be 8 or more characters")
            return None
g1=Gmail.signup()
g2=Gmail.signup()
g1.login()
g2.login()
g1.compose(g2)
g1.compose(g2)#
g2.inbox()
g2.delete()#
g2.inbox()#
g1.sent()
g1.profile()
g2.profile()
g1.logout()
g2.logout()
g1.inbox()
