
# Decorator
def input_error(func):
    """ Decorator
    Handles errors from functions and entered commands.
    """
    def inner(*args, **kwargs) -> Exception:
        try:
            return func(*args, **kwargs)
        except ValueError:
            return "Please enter only nedeed part for command"
        except KeyError:
            return "Enter user name"
        except IndexError:
            return "Please enter all part in command"
        except FileNotFoundError:
            return {}
        except TypeError:
            print("hello")
            
    return inner


@input_error
def add_contact(args: list, contacts: dict) -> str:
    """
    The function is designed to add a new contact to the contact dictionary.
    """
    name, phone = args
    if name in contacts:
        return (f"This name is in your dictionary. Please write another name\n")
    contacts[name] = phone
    return "Contact added."


# Save a new phone number for a contact that already exists in the notebook.
@input_error
def change_contact(args: list, contacts: dict) -> str:

    name, phone = args
    contacts[name] = phone
    return "Contact changed."

def init(contact_file: str) -> dict:
    """
    Initializes reading a file with saved contacts and writing it to the dictionary.
    """
    contacts = read_file(contact_file)
    return contacts


# Command parser.
@input_error
def parse_input(user_input: str) -> tuple[str, list]:
    """
    Responsible for parsing user-entered strings,
    extracting keywords and command modifiers from the string.
    """
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, *args


@input_error
def phone_username(args: list, contacts: dict) -> str:
    """
    Output the phone number for the specified contact to the console.
    """
    name = args[0]
    return f"Phone number {name.capitalize()} is: {contacts[name]}"


@input_error
def read_file(contact_file: str) -> dict:
    """
    Reads a text file with saved contacts and returns a dictionary with contacts.
    """
    contacts = {}

    with open(contact_file, 'r', encoding='utf-8') as file:

        for line in file:    #  mike: 000-000-00-00
            if line == '\n': continue
            name, phone = line.strip().split(': ')
            contacts[name] = phone
    
    return contacts


# The function returns a list of all contacts from the contacts dictionary.
def return_all_contacts(contacts: dict) -> str:

    if not contacts: return f"Your contacts file is clean"
    all_contacts = ""

    for key, value in contacts.items():
        all_contacts += (f"{key.capitalize()} has a phone number {value}\n")
    return all_contacts


def save_contacts(contact_file: str, contacts: dict) -> None:
    """
    Save contacts to a file after closing the program.
    """
    with open(contact_file, 'w') as file:
        for contact, phone in contacts.items():
            file.write(f"{contact}: {phone}\n")


@input_error
def main():

    contacts = {}  # Dictionary for storing names and phone numbers. {"Alex": "0931234567"}
    contact_file = "contacts.txt"   # A file to store names and phone numbers when the program exits.

    commands = '''
    1) exit or close - to exit the application
    2) help - to print this menu
    3) add username phone - to add a new contact
    4) change username phone - to change the phone number your username
    5) all - to print all contacts
    6) phone username - to print phone number your username
    '''
    contacts = init(contact_file)

    print("CONTACTS BOT\n")
    print("Welcome to the assistant bot!")
    print(commands)

    """
        Request-response loop.
        Responsible for receiving data from the user and
        returning a response to the user from the handler function.
    """
    while True:

        user_input = input("Enter your command (enter 'exit' or 'close' to stop): ").strip().lower()
        command, *args = parse_input(user_input)

        # Command handler functions - Responsible for the direct execution of commands.
        if command in ["close", "exit"]:    # Program execution termination function.
            print('Goodbye!')
            save_contacts(contact_file, contacts)
            break

        elif command == 'hello':
            print("How can I help you?")

        elif command == 'help':
            print(commands)

        elif command == 'add':
            print(add_contact(args, contacts))

        elif command == 'change':
            print(change_contact(args, contacts))

        elif command == 'phone':
            print(phone_username(args, contacts))

        elif command == 'all':
            print (return_all_contacts(contacts))

        else:
            print("Invalid command.")
            continue


if __name__ == "__main__":
    main()
