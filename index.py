
with open("contacts.csv", "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=["Name", "Phone"])

    writer.writeheader()

    writer.writerows([
        {"Name": "Akansha", "Phone": "9876543210"},
        {"Name": "Rahul", "Phone": "9876543211"},
        {"Name": "Aman", "Phone": "9876543212"},
        {"Name": "Priya", "Phone": "9876543213"},
        {"Name": "Anjali", "Phone": "9876543214"}
    ])

# Read CSV file
with open("contacts.csv", "r") as file:
    reader = csv.DictReader(file)

    for contact in reader:
        if contact["Name"].startswith("A"):
            print(contact["Name"], contact["Phone"])

