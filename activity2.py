
my_tuple = ("Olsen", "Aeron", "Paduit")

def access_element():
    """Retrieve a value using its index."""
    if not my_tuple:
        print("The tuple is empty.")
        return
    
    try:
        index = int(input(f"Enter index (0 to {len(my_tuple)-1}): "))
        value = my_tuple[index]
        print(f"The element at index {index} is: {value}")
    except IndexError:
        print("Error: Index out of range.")
    except ValueError:
        print("Error: Please enter a valid numerical index.")

def find_index():
    """Return the position of a specific value."""
    value = input("Enter the value to find: ")
    try:
        index = my_tuple.index(value)
        print(f"The value '{value}' is located at index: {index}")
    except ValueError:
        print(f"Error: '{value}' is not in the tuple.")

def concatenate_tuple():
    """Join the current tuple with a new one."""
    global my_tuple
    new_value = input("Enter a new value to add (merging into a new tuple): ")
    
    # New tuple with the single value and add it to the existing one
    new_tuple = (new_value,)
    my_tuple = my_tuple + new_tuple
    print(f"Successfully joined. New tuple: {my_tuple}")

def main():
    """Menu interface to trigger tuple actions."""
    while True:
        print("\n--- Activity 2: Tuple Data Structures ---")
        print(f"Current Tuple: {my_tuple}")
        print("[1] Access Element")
        print("[2] Find Index")
        print("[3] Concatenate")
        print("[4] Exit")
        
        choice = input("Select an option (1-4): ")

        if choice == '1':
            access_element()
        elif choice == '2':
            find_index()
        elif choice == '3':
            concatenate_tuple()
        elif choice == '4':
            print("Exiting program.") 
            break
        else:
            print("Invalid selection. Try again.")

if __name__ == "__main__":
    main()