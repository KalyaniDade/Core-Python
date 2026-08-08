users=[]
def register(func):
    def inner():
        username =input("enter username: ")
        password=input("enter password: ")
        age=int(input("enter age: "))
        if age<18:
            print("age should be greater than or equal to 18")
            return
        if username in users:
            print("username already exists")
            return
        is_upper=False
        is_lower=False
        is_digit=False
        is_special=False
        for i in password:
            if i.isupper():
                is_upper=True
            elif i.islower():
                is_lower=True
            elif i.isdigit():
                is_digit=True
            elif i in "@#$%&*":
                is_special=True
        if len(password)<8:
            print("password must contain at least 8 characters")
            return
        if not (is_upper and is_lower and is_digit and is_special):
            print("invalid password")


            return
        users.append(username)
        func()
    return inner
@register
def register():
    print("registration successful")
register()
register()