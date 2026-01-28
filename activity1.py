# Simple List Data Structure Implementation with Menu Interface
data_list = []

def Add():
    """Adds a new element to the list."""
    item = input("Enter the value you want to add: ")
    data_list.append(item)
    print(f"'{item}' has been added successfully.")

def RemoveByIndex():
    """Removes an element using its (index)."""
    if not data_list:
        print("The list is empty. Nothing to remove.")
        return
    
    try:
        idx = int(input(f"Enter the index to remove (0 to {len(data_list)-1}): "))
        removed_item = data_list.pop(idx)
        print(f"Removed element '{removed_item}' at index {idx}.")
    except ValueError:
        print("Invalid input. Please enter a number.")
    except IndexError:
        print("Error: That index does not exist in the list.")

def Display():
    """Shows all current elements in the list."""
    if not data_list:
        print("The list is currently empty.")
    else:
        print("\n--- Current List Elements ---")
        for i, item in enumerate(data_list):
            print(f"Index {i}: {item}")

def RemoveByValue():
    """Removes a specific value from the list."""
    if not data_list:
        print("The list is empty. Nothing to remove.")
        return

    val = input("Enter the value you want to remove: ")
    if val in data_list:
        data_list.remove(val)
        print(f"'{val}' has been removed from the list.")
    else:
        print(f"Error: '{val}' was not found in the list.")

def main():
    """Main function to provide the menu interface[cite: 2, 4]."""
    while True:
        print("\n--- List Data Structure Menu ---")
        print("[1] Add a New Element")
        print("[2] Remove by Index")
        print("[3] Display All")
        print("[4] Remove by Value")
        print("[5] Exit")
        
        choice = input("Select an option (1-5): ")

        if choice == '1':
            Add()
        elif choice == '2':
            RemoveByIndex()
        elif choice == '3':
            Display()
        elif choice == '4':
            RemoveByValue()
        elif choice == '5':
            print("Exiting the program. Goodbye!") 
            break
        else:
            print("Invalid selection. Please try again.")

# Run the program
if __name__ == "__main__":
    main()