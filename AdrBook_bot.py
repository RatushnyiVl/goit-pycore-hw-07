from custom_classes import *

def input_error(func):
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ValueError:
            return "Give me name and phone"
        except KeyError:
            return "Contact not found."
        except IndexError:
            return "Enter the name as an argument."
        except Exception as e:
            return f"An error occurred: {e}"

    return inner


@input_error
def parse_input(user_input:str):
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, *args

@input_error
def add_contact(args:list, contacts:AddressBook):
    name, phone, *_ = args
    if name in contacts.data:
        return contacts.data[name].add_phone(phone)
    
    new_record = Record(name, phone)
    return contacts.add_record(new_record)

@input_error
def change_contact(args:list, contacts:AddressBook):
    name, old_phone, new_phone, *_ = args
    record_to_change = contacts.find(name)
    if type(record_to_change) == Record:
        return record_to_change.edit_phone(old_phone, new_phone)
    else:
        return record_to_change

@input_error
def show_phone(name:str, contacts:AddressBook):
    return contacts.find(name[0])

@input_error
def show_all(contacts:AddressBook):
    if not contacts:
        return "The list of contacts is empty."
    return "\n".join(str(p) for p in list(contacts.data.values()))

@input_error #done
def add_bday(args:list, contacts:AddressBook):
    name, date, *_ = args
    if name in contacts.data:
        return contacts.data[name].add_birthday(date)
    else:
        return "No such a name in the Address Book"

@input_error    
def show_bday(name:list, contacts: AddressBook):
    if type(contacts.find(name[0])) == str:
        return contacts.find(name[0])
    if not contacts.find(name[0]).birthday:
        return f"{name[0]} has no birthday information"
    else:
        return f"DOB: {contacts.find(name[0]).birthday.value}"
    
def upcomming_bdays(contacts: AddressBook):
    return contacts.get_upcoming_birthdays()
    
def main():
    contacts = AddressBook()

    print("Welcome to the assistant bot!")
    
    while True:
        user_input = input("Enter a command: ")
        command, *args = parse_input(user_input)

        if command in ["close", "exit"]:
            print("Good bye!")
            break
        elif command == "hello":
            print("How can I help you?")
        elif command == 'all':
            print(show_all(contacts))
        elif command == 'add':
            print(add_contact(args, contacts))
        elif command == 'phone':
            print(show_phone(args, contacts))
        elif command == 'change':
            print(change_contact(args, contacts))
        elif command == "add-birthday":
            print(add_bday(args, contacts))
        elif command == "show-birthday":
            print(show_bday(args, contacts))
        elif command == "birthdays":
            print(upcomming_bdays(contacts))
        else:
            print('Invalid command')


if __name__ == "__main__":
    main()
