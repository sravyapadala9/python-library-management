# Library Management System

books = []

while True:
    print("\n===== Library Management System =====")
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Remove Book")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        book = input("Enter Book Name: ")
        author = input("Enter Author Name: ")

        books.append({
            "Book": book,
            "Author": author
        })

        print("Book Added Successfully!")

    elif choice == "2":
        if not books:
            print("No Books Available.")
        else:
            print("\nAvailable Books:")
            for b in books:
                print("Book:", b["Book"])
                print("Author:", b["Author"])
                print("---------------------")

    elif choice == "3":
        search = input("Enter Book Name: ")
        found = False

        for b in books:
            if b["Book"].lower() == search.lower():
                print("\nBook Found")
                print("Book:", b["Book"])
                print("Author:", b["Author"])
                found = True
                break

        if not found:
            print("Book Not Found.")

    elif choice == "4":
        remove = input("Enter Book Name to Remove: ")
        found = False

        for b in books:
            if b["Book"].lower() == remove.lower():
                books.remove(b)
                print("Book Removed Successfully!")
                found = True
                break

        if not found:
            print("Book Not Found.")

    elif choice == "5":
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")