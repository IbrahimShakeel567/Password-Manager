def main():
    while True:
    
        print("\n------Password Manager ---")
        print("1. Add New Password ")
        print("2. View Stored Password ")
        print("3. Search for Password ")
        print("4. Exit ")

        choice = input("Enter your choice (1-4): ")

        if choice == '1':
            add_password()
        elif choice == '2':
            view_passwords()
        elif choice == '3':
            search_passwords()
        elif choice == '4':
            print("Goodbye Have a good day!")
            break
        else:
            print("Please try again with a valid input. ")
            
    
def add_password():
    website = input("Please enter website/app name: ")
    user = input("Please enter your user: ")
    password = input("PLease enter your password: ")

    with open("passwords.txt", "a") as file:
        file.write(f"{website} | {user} | {password}\n")
        
    print("Password saved successfully")

def view_passwords():
    try:
        with open("passwords.txt", "r") as file:
            lines = file.readlines()
            if lines:
                print("\nSaved Passwords: ")
                for line in lines:
                    print(line.strip())
            else:
                print("No passwords saved yet.")
    except FileNotFoundError:
        print("No passwords file found")

def search_passwords():
    search = input("Enter website/app name to search: ").lower()
    found = False

    try:
        with open("passwords.txt", "r") as file:
            for line in file:
                if search in line.lower():
                    print("Found:", line.strip())
                    found = True
        if not found:
            print("No matching entry found.")
    except FileExistsError:
        print("No passwords file found.")

 
if __name__ == "__main__":
    main()

