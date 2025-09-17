# cli.py
from books import *
from members import *
from borrow import *
from reports import *

def main():
    while True:
        print("\n--- Library Management ---")
        choice = input("Choose: books/members/borrow/reports/exit: ").strip().lower()

        if choice == "books":
            action = input("Action: all/id/add/update/delete: ").strip().lower()
            if action == "all": print(get_all_books())
            elif action == "id": print(get_book_by_id(int(input("Book ID: "))))
            elif action == "add":
                title = input("Title: ")
                author = input("Author: ")
                print(add_book(title, author))
            elif action == "update":
                bid = int(input("Book ID: "))
                title = input("New title (or blank): ")
                author = input("New author (or blank): ")
                print(update_book(bid, title or None, author or None))
            elif action == "delete":
                bid = int(input("Book ID: "))
                print(delete_book(bid))
        elif choice == "members":
            action = input("Action: all/id/add/update/delete: ").strip().lower()
            if action == "all": print(get_all_members())
            elif action == "id": print(get_member_by_id(int(input("Member ID: "))))
            elif action == "add":
                name = input("Name: ")
                email = input("Email: ")
                print(add_member(name, email))
            elif action == "update":
                mid = int(input("Member ID: "))
                name = input("New name (or blank): ")
                email = input("New email (or blank): ")
                print(update_member(mid, name or None, email or None))
            elif action == "delete":
                mid = int(input("Member ID: "))
                print(delete_member(mid))
        elif choice == "borrow":
            action = input("Action: borrow/return/list: ").strip().lower()
            if action == "borrow":
                mid = int(input("Member ID: "))
                bid = int(input("Book ID: "))                    
                print(borrow_book(mid, bid))
            elif action == "return":
                rid = int(input("Borrow Record ID: "))
                print(return_book(rid))
            elif action == "list":
                mid = input("Member ID (optional): ")
                mid = int(mid) if mid else None                    
                print(get_borrowed_books(mid))
        elif choice == "reports":
                print("1. Overdue books\n2. Most borrowed books")
                r = input("Choose report: ").strip()
                if r == "1": print(overdue_books())
                elif r == "2": print(most_borrowed_books())
                elif choice == "exit":
                    break
                else:
                    print("Invalid choice")

if __name__ == "__main__":
    main()