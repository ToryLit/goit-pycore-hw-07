from decorators.errors import input_error
from models import AddressBook, Record

def handle_existing_contact(record, new_phone):
    print(f"Contact {record.name.value} already exists. Current details: {record}")

    choice = (
        input("Action: [a]dd new, [c]hange existing, or [any] to cancel: ")
        .strip()
        .lower()
    )

    if choice in ["a", "add"]:
        if record.find_phone(new_phone):
            return None, "This phone already exists."
        record.add_phone(new_phone)
        return None, f"New phone {new_phone} added."

    if choice in ["c", "change"]:
        if len(record.phones) == 1:
            old_phone = record.phones[0].value
        else:
            print("Multiple numbers found:")
            for i, p in enumerate(record.phones):
                print(f"{i + 1}. {p.value}")
            idx = input("Enter index of the number to replace: ").strip()

            if idx.isdigit() and 1 <= int(idx) <= len(record.phones):
                old_phone = record.phones[int(idx) - 1].value
            else:
                return None, "Invalid index. Operation canceled."

        record.edit_phone(old_phone, new_phone)
        return None, f"Updated {old_phone} to {new_phone}."

    return None, "Operation canceled."


@input_error
def add_contact(args, book: AddressBook):
    name, phone = args
    record = book.find(name)

    if record:
        try:
            _, message = handle_existing_contact(record, phone)
            return message
        except ValueError as e:
            return f"Error: {e}"

    new_record = Record(name)
    try:
        new_record.add_phone(phone)
        book.add_record(new_record)
        return "Contact added."
    except ValueError as e:
        return f"Error: {e}"


@input_error
def change_contact(args, book: AddressBook):
    name, old_phone, new_phone = args
    record = book.find(name)
    if record:
        try:
            record.edit_phone(old_phone, new_phone)
            return f"Contact {name} updated."
        except ValueError as e:
            return f"Error: {e}"

    else:
        raise KeyError


@input_error
def show_phone(args, book: AddressBook):
    if not args:
        raise IndexError
    name = args[0]
    record = book.find(name)

    if record:
        phones = '; '.join(p.value for p in record.phones)
        return f"{name}: {phones}"
    else:
        raise KeyError


@input_error
def show_all(book: AddressBook):
    if not book.data:
        return "Contact list is empty."
    contact_list = [str(record) for record in book.data.values()]

    return "\n".join(contact_list)


@input_error
def delete_contact(args, book: AddressBook):
    if not args:
        raise IndexError
    name = args[0]
    if book.find(name):
        book.delete(name)
        return f"Contact {name} deleted."
    else:
        raise KeyError


@input_error
def remove_phone(args, book: AddressBook):
    name, phone = args
    record = book.find(name)
    if not record:
        raise KeyError
    
    if record.find_phone(phone):
        record.remove_phone(phone)
        return f"Phone {phone} removed from {name}."
    else:
        return f"Error: Phone {phone} not found."
    