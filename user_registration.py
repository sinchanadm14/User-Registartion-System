users = []

while True:
    print("\n--- User Registration System ---")
    print("1. Register")
    print("2. Login")

    choice = input("Enter your choice: ")

    if choice == "1":
        print("\n--- Register ---")

        first_name = input("Enter First Name: ")
        last_name = input("Enter Last Name: ")
        email = input("Enter Email: ")
        password = input("Enter Password: ")

       
        email_exists = False

        for user in users:
            if user["email"] == email:
                email_exists = True
                break

        if email_exists:
            print("User already exists.")
            print("Please login.")
        else:
            user = {
                "first_name": first_name,
                "last_name": last_name,
                "email": email,
                "password": password
            }

            users.append(user)

            print("Registration successful.")

    elif choice == "2":
        print("\n--- Login ---")

        email = input("Enter Email: ")
        password = input("Enter Password: ")

        user_found = False

        for user in users:
            if user["email"] == email:
                user_found = True

                if user["password"] == password:
                    print(user["first_name"], "logged in successfully.")
                else:
                    print("Either email or password doesn't match.")
                    print("Please try again.")

                break

        if not user_found:
            print("User not found!")
            print("Please register.")

    else:
        print("Invalid choice. Please try again.")