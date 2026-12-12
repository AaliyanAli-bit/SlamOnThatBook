slam_book = {}

print("=== CREATE YOUR SLAM BOOK (PART 1) ===")

name = input("Enter your friend's name: ")
nickname = input("Enter their nickname: ")
phone = input("Enter their phone number: ")
color = input("Enter their favorite color: ")
hobby = input("Enter their favorite hobby: ")

slam_book["Name"] = name
slam_book["Nickname"] = nickname
slam_book["Phone"] = phone
slam_book["Favorite Color"] = color
slam_book["Hobby"] = hobby

print("\n--- SLAM BOOK ENTRY ---")
for key, value in slam_book.items():
    print(f"{key}: {value}")

slam_book = {}

def add_entry():
    name = input("\nEnter friend's name: ")
    slam_book[name] = {
        "Nickname": input("Enter their nickname: "),
        "Phone": input("Enter their phone number: "),
        "Favorite Color": input("Enter their favorite color: "),
        "Hobby": input("Enter their favorite hobby: ")
    }
    print(f"\n{name} has been added to your Slam Book!")

def view_all():
    if not slam_book:
        print("\nYour Slam Book is empty.")
        return
    print("\n=== ALL SLAM BOOK ENTRIES ===")
    for name, details in slam_book.items():
        print(f"\nName: {name}")
        for key, val in details.items():
            print(f"  {key}: {val}")

def search_entry():
    query = input("\nEnter the name to search: ")
    if query in slam_book:
        print(f"\nFound entry for {query}:")
        for key, val in slam_book[query].items():
            print(f"  {key}: {val}")
    else:
        print(f"\nNo entry found for '{query}'.")

while True:
    print("\n--- SLAM BOOK MENU ---")
    print("1. Add Friend Entry")
    print("2. View All Entries")
    print("3. Search for a Friend")
    print("4. Exit")
    
    choice = input("Choose an option (1-4): ")
    
    if choice == "1":
        add_entry()
    elif choice == "2":
        view_all()
    elif choice == "3":
        search_entry()
    elif choice == "4":
        print("\nExiting Slam Book. Goodbye!")
        break
    else:
        print("\nInvalid choice. Please choose 1, 2, 3, or 4.")