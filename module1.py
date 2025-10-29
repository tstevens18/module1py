
# Hardcoded user database with username -> role mappings
# In a real application, this would be stored in a database
USERS = {
    "trevor": "admin",      # Admin user with full access
    "stevens": "user"       # Regular user with limited access
}

def login():
    """Simulate a login prompt."""
    # Get username input from user
    username = input("Enter username: ").strip()
    
    # Check if the username exists in our user database
    if username in USERS:
        # Retrieve the user's role from the database
        role = USERS[username]
        print(f"Welcome, {username}! You are logged in as '{role}'.")
        # Return session object containing user info
        return {"username": username, "role": role}
    else:
        # User not found - login failed
        print("Login failed: user not found.")
        return None


# Protected action: Only accessible to admin users
def admin_action():
    """Perform admin-only operations (e.g., changing system settings)"""
    print("Admin action: Changing settings ")

# Protected action: Only accessible to regular users
def user_action():
    """Perform user-level operations (e.g., viewing profile)"""
    print("User action: Viewing profile")

def main():
    """Main application flow: authenticate user and handle protected actions"""
    # Step 1: Attempt user login
    session = login()
    
    # If login failed, exit the program
    if not session:
        return
    
    # Step 2: Show available actions menu
    print("\nChoose an action:")
    print("1. Admin action (admins only)")
    print("2. User action (users only)")
    
    # Step 3: Get user's choice
    choice = input("Enter choice (1 or 2): ").strip()
    
    # Step 4: Extract user's role from session
    role = session["role"]
    
    # Step 5: Check access control and execute action based on role
    if choice == "1":
        # Admin action - check if user has admin role
        if role == "admin":
            admin_action()
        else:
            print("Access denied: Admins only")
    elif choice == "2":
        # User action - check if user has user role
        if role == "user":
            user_action()
        else:
            print("Access denied: Users only")
    else:
        # Invalid choice entered
        print("Invalid choice.")

if __name__ == "__main__":
    main()
