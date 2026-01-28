
my_set = set()

def add_element():
    """Insert a new unique value."""
    val = input("Enter a value to add: ")
    my_set.add(val)
    print(f"Current set contents: {my_set}")

def discard_element():
    """Remove a specific value from the set."""
    if not my_set:
        print("The set is already empty.")
        return
        
    val = input("Enter the value to discard: ")
    # .discard() is used because it doesn't raise an error if the value is missing 
    my_set.discard(val)
    print(f"Updated set contents: {my_set}")

def union_operation():
    """Combine the current set with a second set to show all unique items."""
    print("\n--- Union Operation ---")
    second_set_input = input("Enter items for a second set (separated by space): ")
    
    # Create a second set from user input
    second_set = set(second_set_input.split())
    
    # Perform the union operation 
    result_set = my_set.union(second_set)
    
    print(f"Your Set: {my_set}")
    print(f"Second Set: {second_set}")
    print(f"Union Result (All unique items): {result_set}")

def main_menu():
    """The menu interface to trigger set actions."""
    while True:
        print("\n--- Activity 3: Set Data Structures ---")
        print("[1] Add Element")
        print("[2] Discard Element")
        print("[3] Union Operation")
        print("[4] Exit")
        
        choice = input("Enter your choice (1-4): ")

        if choice == '1':
            add_element() 
        elif choice == '2':
            discard_element() 
        elif choice == '3':
            union_operation() 
        elif choice == '4':
            print("Exiting program.") 
            break
        else:
            print("Invalid choice, please try again.")

if __name__ == "__main__":
    main_menu()