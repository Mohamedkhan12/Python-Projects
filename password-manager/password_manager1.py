from cryptography.fernet import Fernet

'''def write_key():
  key = Fernet.generate_key()
  with open("key.key", "wb") as key_file:
    key_file.write(key)'''

def load_key():
  file = open("key.key", "rb")
  key = file.read()
  file.close()
  return key

key = load_key() 
fer = Fernet(key)

def view():
  with open('passwords.txt', 'r') as f:
    for line in f.readlines():
      data = line.rstrip()
      user, passw = data.split("|")
      print("User:", user, "| Password:",
                  fer.decrypt(passw.encode()).decode())


def add():
  name = input("Account name: ")
  pwd = input("Password: ")

  with open('passwords.txt', 'a') as f:
        f.write(name + "|" + fer.encrypt(pwd.encode()).decode() + "\n")

def clear_file():
    confirm = input("This will ERASE all saved passwords. Type YES to continue: ")
    if confirm.upper() == "YES":
        open("passwords.txt", "w").close()
        print("Password file cleared.")
    else:
        print("Cancelled.")
  

while True:
  mode = input("Would you like to add a password or view an existing one, or press Q to quit. Do u want to delete all the passwords.press (view/add/clear)" ).lower()

  if mode == "q":
    break

  if mode == "add":
    add()
  if mode == "view":
    view()
  if mode == "clear":
    clear_file()
  else:
    continue