# file_handling_demo.py
# Demonstrates file handling and CSV operations in Python

import csv

# -------- TEXT FILE OPERATIONS --------

# 1️⃣ Create and write data to a text file
try:
    with open("users.txt", "w") as file:
        name = input("Enter your name: ")
        role = input("Enter your role: ")
        file.write(f"Name: {name}\n")
        file.write(f"Role: {role}\n")
    print("Data written to users.txt")

except Exception as e:
    print("Error while writing file:", e)

# 2️⃣ Read file contents
try:
    with open("users.txt", "r") as file:
        print("\nReading users.txt:")
        print(file.read())

except FileNotFoundError:
    print("File not found!")

# 3️⃣ Append data to file
with open("users.txt", "a") as file:
    file.write("Status: Active\n")

print("Data appended successfully")

# -------- CSV FILE OPERATIONS --------

# 4️⃣ Create and write data to CSV file
with open("students.csv", "w", newline="") as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(["ID", "Name", "Course"])
    writer.writerow([101, "Aman", "Python"])
    writer.writerow([102, "Neha", "Data Science"])
    writer.writerow([103, "Ravi", "Web Development"])

print("\nCSV file created and data written")

# 5️⃣ Read CSV file
with open("students.csv", "r") as csvfile:
    reader = csv.reader(csvfile)
    print("\nReading students.csv:")
    for row in reader:
        print(row)
