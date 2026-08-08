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
        name=input("enter your name:")
        email=input("enter your email:")
        password=input("enter password:")
        return cls(name,email,password)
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
            self.sen.append(subject)
            user.inbx.append(subject)
            print("mail sent successfully")
        else:
            print("login first")
    def inbox(self):
        if self.logged:
            print("Inbox")
            for i in self.inbx:
                print(i)
        else:
            print("login first")
    def sent(self):
        if self.logged:
            print("sent mails")
            for i in self.sen:
                print(i)
        else:
            print("login first")
    def profile(self):
        print(f"{self.name} Profile")
        print(f"Name:{self.name}")
        print(f"Email:{self.email}")
        print(f"Inbox:{len(self.inbx)}")
        print(f"Sent:{len(self.sen)}")
    # @staticmethod
    # def validate(password,username,email):
    #     upper=0
    #     digit=0
    #     special=0
    #     for i in password:
    #         if i.isupper():
    #             upper+=1
    #         elif i.isdigit():
    #             digit+=1
    #         elif not i.isalnum():
    #             special += 1
    #     return len(password)>=8 and upper>=1 and digit>=1 and special>=1 and len(username)>=3 and "@" in email and "." in email
g1=Gmail.signup()
g2=Gmail.signup()
g1.login()
g2.login()
g1.compose(g2)
g2.inbox()
g1.sent()
g1.profile()
g2.profile()
g1.logout()
g2.logout()