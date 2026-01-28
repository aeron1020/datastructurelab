
# Example: {'Name': 'Phone Number'}
contact_list = {}

def AddUpdate():
    """Adds a new key or updates the value of an existing key."""
    key = input("Enter the Key (e.g., Name): ")
    value = input("Enter the Value (e.g., Email or Phone): ")
    # Dictionaries 
    contact_list[key] = value
    print(f"Record for '{key}' has been saved.")

def RemovePair():
    """Deletes a record using its specific key."""
    if not contact_list:
        print("The list is empty.")
        return
        
    key = input("Enter the Key you want to delete: ")
    if key in contact_list:
        del contact_list[key]
        print(f"Successfully removed '{key}'.")
    else:
        print(f"Error: Key '{key}' not found.")

def DisplayAll():
    """Lists all keys and their corresponding values."""
    if not contact_list:
        print("The contact list is currently empty.")
    else:
        print("\n--- Current Dictionary Records ---")
        for key, value in contact_list.items():
            print(f"Key: {key} | Value: {value}")

def SearchValue():
    """Uses a key to find and display its value."""
    key = input("Enter the Key you are searching for: ")
    if key in contact_list:
        print(f"Found: The value for '{key}' is '{contact_list[key]}'.")
    else:
        print(f"No record found for '{key}'.")

def main():
    """Main menu to trigger operations."""
    while True:
        print("\n--- Activity 4: Dictionary Menu ---")
        print("[1] Add/Update Element")
        print("[2] Remove Pair")
        print("[3] Display All")
        print("[4] Search Value")
        print("[5] Exit")
        
        choice = input("Select an option (1-5): ")

        if choice == '1':
            AddUpdate()  
        elif choice == '2':
            RemovePair()  
        elif choice == '3':
            DisplayAll()  
        elif choice == '4':
            SearchValue() 
        elif choice == '5':
            print("Exiting Dictionary Program. Goodbye!") 
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()