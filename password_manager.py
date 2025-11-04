from cryptography.fernet import Fernet

master_pwd = input("What is the master password?")

def write_key():
    key = Fernet.generate_key()
    with open("key.key","wb")as key_file:
        key_file.write(key)

def view():
    with open('password.txt', 'r') as f:#That line of code opens the file named password.txt in read-only mode. The with statement is excellent because it ensures the file is automatically closed for you once the indented block of code is finished, even if an error occurs.
        for line in f.readlines():
            data = line.rstrip()
            user , passw = data.split("|")
            print("user:",user,"| password;",fer.decrypt(passw.encode()).decode)
def add():
    
    name = input('account name : ')
    pwd = input("password : ")
    with open('password.txt', 'a') as f:
        f.write(name + "|" + pwd + "\n")
        
while True:
    mode = input("woud you like to add a new password or view existing ones(view , add)? enter q to quit ").lower()
    if mode == "q":
        print("thank you!")
        break
    if mode == "view":
        view()
    elif mode == "add":
        add()
    else:
        print("invalid mode")
        continue