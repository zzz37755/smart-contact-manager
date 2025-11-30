# Smart Contact & User Management System
# Covers: variables, loops, conditions, list, set, dict, tuple, functions

# ---------- GLOBAL DATA ----------
contacts = {}           # phone -> {name, email, tags}
recent_contacts = []    # list of (name, phone) tuples


# ---------- HELPER FUNCTIONS ----------

def show_menu():
    print("\n==== SMART CONTACT MANAGER ====")
    print("1. Add New Contact")
    print("2. View All Contacts")
    print("3. Search Contact by Name")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Show Unique Tags (Set)")
    print("7. Show Recently Viewed Contacts")
    print("0. Exit")


def add_recent_contact(name, phone):
    """
    Recent contacts list में (name, phone) tuple add करो.
    सिर्फ last 5 recent contacts store करेंगे।
    """
    pair = (name, phone)  # tuple use
    recent_contacts.append(pair)
    # अगर length 5 से ज्यादा हो गई तो सबसे पुराना हटा दो
    if len(recent_contacts) > 5:
        recent_contacts.pop(0)


# ---------- CORE FEATURES ----------

def add_contact():
    print("\n--- Add New Contact ---")
    phone = input("Enter phone number: ").strip()

    if phone in contacts:
        print("This phone number already exists! Use update option instead.")
        return

    name = input("Enter name: ").strip()
    email = input("Enter email (optional, press Enter to skip): ").strip()

    tags_input = input("Enter tags (comma separated, e.g. friend,family,office): ").strip()
    if tags_input:
        # split करके set में बदल देंगे
        tags_list = [tag.strip().lower() for tag in tags_input.split(",")]
        tags = set(tags_list)
    else:
        tags = set()

    # dictionary में save
    contacts[phone] = {
        "name": name,
        "email": email,
        "tags": tags
    }

    print(f"Contact for {name} saved successfully!")


def view_all_contacts():
    print("\n--- All Contacts ---")
    if not contacts:
        print("No contacts found.")
        return

    # loop through dictionary
    for phone, info in contacts.items():
        name = info["name"]
        email = info["email"]
        tags = ", ".join(info["tags"]) if info["tags"] else "No tags"
        print("-------------------------")
        print(f"Name : {name}")
        print(f"Phone: {phone}")
        print(f"Email: {email if email else 'Not provided'}")
        print(f"Tags : {tags}")


def search_contact():
    print("\n--- Search Contact by Name ---")
    search_name = input("Enter name to search: ").strip().lower()

    found = False
    for phone, info in contacts.items():
        if info["name"].lower() == search_name:
            found = True
            print("\nContact found:")
            print(f"Name : {info['name']}")
            print(f"Phone: {phone}")
            print(f"Email: {info['email'] if info['email'] else 'Not provided'}")
            print(f"Tags : {', '.join(info['tags']) if info['tags'] else 'No tags'}")

            # recent contacts में add
            add_recent_contact(info["name"], phone)

    if not found:
        print("No contact found with that name.")


def update_contact():
    print("\n--- Update Contact ---")
    phone = input("Enter phone number of contact to update: ").strip()

    if phone not in contacts:
        print("No contact found with this phone number.")
        return

    contact = contacts[phone]
    print(f"Current Name : {contact['name']}")
    print(f"Current Email: {contact['email'] if contact['email'] else 'Not provided'}")
    print(f"Current Tags : {', '.join(contact['tags']) if contact['tags'] else 'No tags'}")

    # क्या update करना है?
    new_name = input("Enter new name (press Enter to keep same): ").strip()
    new_email = input("Enter new email (press Enter to keep same): ").strip()
    new_tags = input("Enter new tags comma separated (press Enter to keep same): ").strip()

    if new_name:
        contact["name"] = new_name
    if new_email:
        contact["email"] = new_email
    if new_tags:
        tag_list = [t.strip().lower() for t in new_tags.split(",")]
        contact["tags"] = set(tag_list)

    contacts[phone] = contact
    print("Contact updated successfully!")


def delete_contact():
    print("\n--- Delete Contact ---")
    phone = input("Enter phone number to delete: ").strip()

    if phone in contacts:
        deleted_name = contacts[phone]["name"]
        del contacts[phone]
        print(f"Contact for {deleted_name} deleted.")
    else:
        print("No contact found with this phone number.")


def show_unique_tags():
    print("\n--- Unique Tags in All Contacts (Using Set) ---")
    all_tags = set()

    for info in contacts.values():
        all_tags.update(info["tags"])  # set update

    if not all_tags:
        print("No tags found.")
    else:
        print("Tags:", ", ".join(all_tags))


def show_recent_contacts():
    print("\n--- Recently Viewed Contacts ---")
    if not recent_contacts:
        print("No recent contacts yet.")
        return

    # list of tuples
    for name, phone in recent_contacts:
        print(f"{name} ({phone})")


# ---------- MAIN LOOP ----------

def main():
    while True:
        show_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_contact()
        elif choice == "2":
            view_all_contacts()
        elif choice == "3":
            search_contact()
        elif choice == "4":
            update_contact()
        elif choice == "5":
            delete_contact()
        elif choice == "6":
            show_unique_tags()
        elif choice == "7":
            show_recent_contacts()
        elif choice == "0":
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice! Please try again.")


# Program start
if __name__ == "__main__":
    main()
