from decorators.errors import input_error
from models import AddressBook

@input_error
def add_birthday(args, book: AddressBook):
    if len(args) < 2:
        raise IndexError
    name, birthday = args
    record = book.find(name)
    if record:
        record.add_birthday(birthday)
        return f"Birthday added for {name}."
    else:
        raise KeyError

@input_error
def show_birthday(args, book: AddressBook):
    if not args:
        raise IndexError
    name = args[0]
    record = book.find(name)
    if record:
        if record.birthday:
            return f"{name}'s birthday: {record.birthday.value.strftime('%d.%m.%Y')}"
        return f"No birthday set for {name}."
    else:
        raise KeyError

@input_error
def birthdays(book: AddressBook):
    upcoming = book.get_upcoming_birthdays()
    if not upcoming:
        return "No birthdays in the next 7 days."
    
    result = []
    for entry in upcoming:
        result.append(f"{entry['name']}: {entry['congratulation_date']}")
    return "\n".join(result)
