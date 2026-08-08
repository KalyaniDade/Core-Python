def login(fun):
    def inner():
        un=input("Username: ")
        ps=input("Password: ")
        if un=="Kalyani" and ps=="Test@12":
            fun()
        else:
            print("Invalid Credentials.")
    return inner
@login
def file():
    print("Secure File.")
file()