import csv
def write_csv():
    with open("example.csv", "w", newline="") as file:
        writer = csv.writer(file)
        print("Enter data for CSV file (Name, Age, City)")
        name = input("Enter Name: ")
        age = input("Enter Age: ")
        city = input("Enter City: ")
        writer.writerow(["Name", "Age", "City"])  # Header
        writer.writerow([name, age, city])
    print("Data written successfully!\n")
def read_csv():
    try:
        with open("example.csv", "r") as file:
            reader = csv.reader(file)
            print("\n--- CSV File Content ---")
            for row in reader:
                print(row)
            print("------------------------\n")
    except FileNotFoundError:
        print("CSV File not found! Please write data first.\n")
def append_csv():
    with open("example.csv", "a", newline="") as file:
        writer = csv.writer(file)
        print("Enter data to append (Name, Age, City)")
        name = input("Enter Name: ")
        age = input("Enter Age: ")
        city = input("Enter City: ")
        writer.writerow([name, age, city])
    print("Data appended successfully!\n")
while True:
    print("===== CSV File Handling Menu =====")
    print("1. Write to CSV File")
    print("2. Read from CSV File")
    print("3. Append to CSV File")
    print("4. Exit")
    choice = input("Enter your choice (1-4): ")
    if choice == "1":
        write_csv()
    elif choice == "2":
        read_csv()
    elif choice == "3":
        append_csv()
    elif choice == "4":
        print("Exiting program...")
        break
    else:
        print("Invalid choice! Try again.\n")
