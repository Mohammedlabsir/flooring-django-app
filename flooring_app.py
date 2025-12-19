import json

DATA_FILE = "data.json"

clients = []
projects = []


def save_data():
    data = {
        "clients": clients,
        "projects": projects
    }
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2)


def load_data():
    global clients, projects
    try:
        with open(DATA_FILE, "r") as f:
            data = json.load(f)
            clients = data["clients"]
            projects = data["projects"]
    except FileNotFoundError:
        pass


def add_client():
    name = input("Client name: ")
    phone = input("Phone: ")
    address = input("Address: ")

    clients.append({
        "name": name,
        "phone": phone,
        "address": address
    })


def list_clients():
    if not clients:
        print("No clients yet.")
        return

    for i, c in enumerate(clients, 1):
        print(f"{i}) {c['name']} | {c['phone']} | {c['address']}")


def add_project():
    if not clients:
        print("Add client first.")
        return

    list_clients()
    i = int(input("Client number: ")) - 1
    if i < 0 or i >= len(clients):
        print("Invalid client number.")
        return

    services = input("Services (Install, Sand & Finish): ")
    wood = input("Wood type: ")
    sqft = input("Sqft: ")
    sqft = float(sqft) if sqft else 0

    projects.append({
        "client": clients[i]["name"],
        "services": services,
        "wood": wood,
        "sqft": sqft
    })


def list_projects():
    if not projects:
        print("No projects yet.")
        return

    for i, p in enumerate(projects, 1):
        print(f"{i}) {p['client']} | {p['services']} | {p['wood']} | {p['sqft']} sqft")


def main():
    load_data()

    while True:
        print("\n1 Add client")
        print("2 List clients")
        print("3 Add project")
        print("4 List projects")
        print("0 Exit")

        choice = input("Choose: ")

        if choice == "1":
            add_client()
        elif choice == "2":
            list_clients()
        elif choice == "3":
            add_project()
        elif choice == "4":
            list_projects()
        elif choice == "0":
            save_data()
            print("Bye 👋")
            break


main()
