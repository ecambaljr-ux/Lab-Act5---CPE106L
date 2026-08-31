import sqlite3

# Connect to a local database (creates 'lab5.db' automatically)
conn = sqlite3.connect('lab5.db')
cursor = conn.cursor()

# Create the table based on the slide example
cursor.execute('''
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    status TEXT NOT NULL
)
''')

# Clear the table so you get a fresh start every time you run the script
cursor.execute('DELETE FROM tasks')

# 3 meaningful test cases (as required by the instructions)
test_cases = [
    ("Set up WSL", "done"),
    ("Write Python script", "in progress"),
    ("Take output screenshots", "pending")
]

# Insert all test cases into the database
cursor.executemany('''
INSERT INTO tasks(title, status) 
VALUES (?, ?)
''', test_cases)

# Save the changes
conn.commit()

# Retrieve and display the records
print("Executing SELECT * FROM tasks...\n")
cursor.execute('SELECT * FROM tasks')
records = cursor.fetchall()

print("--- Current Tasks in Database ---")
for row in records:
    print(f"ID: {row[0]} | Title: {row[1]} | Status: {row[2]}")

# Close the database connection
conn.close()