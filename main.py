from models import AddressBook
from handlers.utils import parse_input
from handlers.contact_handlers import (
    add_contact,
    change_contact,
    show_phone,
    show_all,
    delete_contact,
    remove_phone
)
from handlers.birthday_handlers import (
    add_birthday,
    show_birthday,
    birthdays
)

from colorama import Fore


def main():
    book = AddressBook()
    print("Welcome to the assistant bot!")
    while True:
        user_input = input("Enter a command: ")
        command, *args = parse_input(user_input)
        result = None
        if command in ["close", "exit"]:
            print("Good bye!")
            break
        elif command == "hello":
            result = "How can I help you?"
        elif command == "add":
            result = add_contact(args, book)
        elif command == "delete":
            result = delete_contact(args, book)
        elif command == "remove-phone":
            result = remove_phone(args, book)
        elif command == "change":
            result = change_contact(args, book)
        elif command == "phone":
            result = show_phone(args, book)
        elif command == "all":
            result = show_all(book)
        elif command == "add-birthday":
            result = add_birthday(args, book)
        elif command == "show-birthday":
            result = show_birthday(args, book)
        elif command == "birthdays":
            result = birthdays(book)
        else:
            result = "Error: Invalid command."

        if result:
            if result.startswith("Error"):
                print(f"{Fore.RED}{result}{Fore.RESET}")
            else:
                print(result)


if __name__ == "__main__":
    main()
