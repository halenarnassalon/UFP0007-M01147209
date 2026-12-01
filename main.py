import csv
from storage import load_items, save_items
from datetime import date as calendar_date
from inventory import add_item, describe, find_item

def run_menu(items):
    while True:
        print("/n1 Add  2 View all  3 Search by ID   4 Rename")
        print("5 Lend   6 Return     7 Show overdue  0 Exit")
        choice = input ("Choice: ").strip()

        if choice == "0":
            return 

        try:
            if choice == "1":
                kind = input ("Type (laptop/camera): ")
                item_id = input ("ID: ")
                name = input ("Name: ")
                item = add_item(items, kind, item_id, name)
                print(describe(item))

            elif choice == "2":
                if not items: 
                    print ("Inventory is empty")
                for item in items.values():
                    print(describe(item))

            elif choice == "3":
                item = find_item(items, input("ID: "))
                print(describe(item))

            elif choice == "4":
                item = find_item(items, input("ID: "))
                new_name = input("New name: ")
                item.rename(new_name)
                print(describe(item))

            elif choice == "5":
                item = find_item(items, input("ID: "))
                borrower = input("Borrower alias: ")
                item.lend(borrower, calendar_date.today())
                print(describe(item))

            elif choice == "6":
                item = find_item(items , input("ID: "))
                item.return_item()
                print(describe(item))

            elif choice == "7":
                today = calendar_date.today()
                found_overdue = False

                for item in items.values():
                    if item.is_overdue(today):
                        print(describe(item))
                        found_overdue = True

                if not found_overdue:
                    print("No overdue loans")

            else:
                print("Choose a menu number from 0 to 7")

        except ValueError as error:
            print(error)

def main():
    try:
        items = load_items()
    except (OSError, ValueError, csv.Error) as error:
        print(f"Cannot load inventorr: {error}")
        return
    while True:
        run_menu(items)

        try: 
            save_items(items)
            break
        except OSError as error:
            print(f"Save failed: {error}")
            print("Fix the file problem and choose 0 to try again")

    print("Saved, Goodbye")


if __name__ == "__main__":
    main()