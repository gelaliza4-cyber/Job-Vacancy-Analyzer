import sqlite3
from pathlib import Path

# Store the database in the main project folder
BASE_DIR = Path(__file__).resolve().parent.parent
DATABASE_PATH = BASE_DIR / "vacancies.db"

# Connect to the database
connection = sqlite3.connect(DATABASE_PATH)

# Create a cursor to execute SQL commands
cursor = connection.cursor()


# Create the vacancies table if it doesn't exist
cursor.execute("""
    CREATE TABLE IF NOT EXISTS vacancies (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        job_title TEXT NOT NULL,
        company TEXT NOT NULL,
        description TEXT NOT NULL
    )
""")


# Create a table to store the user's skills
cursor.execute("""
    CREATE TABLE IF NOT EXISTS my_skills (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        skill_name TEXT NOT NULL UNIQUE
    )
""")


# Create a table for custom recognized skills
cursor.execute("""
    CREATE TABLE IF NOT EXISTS custom_skills (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        skill_name TEXT NOT NULL UNIQUE
    )
""")


# Save the changes
connection.commit()

# Close the connection
connection.close()


# Save a new vacancy to the database
def add_vacancy(job_title, company, description):
    connection = sqlite3.connect(DATABASE_PATH)
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO vacancies (job_title, company, description)
        VALUES (?, ?, ?)
    """, (job_title, company, description))

    connection.commit()
    connection.close()

    
# Retrieve all saved vacancies from the database
def get_vacancies():
    connection = sqlite3.connect(DATABASE_PATH)
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM vacancies")

    vacancies = cursor.fetchall()

    connection.close()

    return vacancies


def delete_vacancy(vacancy_id):
    connection = sqlite3.connect(DATABASE_PATH)
    cursor = connection.cursor()
    cursor.execute("DELETE FROM vacancies WHERE id = ?", (vacancy_id,))
    connection.commit()
    connection.close()


# Save a user's skill to the database
def add_skill(skill_name):
    connection = sqlite3.connect(DATABASE_PATH)
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO my_skills (skill_name)
        VALUES (?)
    """, (skill_name,))

    connection.commit()
    connection.close()


# Retrieve all skills saved by the user
def get_my_skills():
    connection = sqlite3.connect(DATABASE_PATH)
    cursor = connection.cursor()

    # Retrieve all skills in alphabetical order
    cursor.execute("SELECT * FROM my_skills ORDER BY skill_name")

    skills = cursor.fetchall()

    connection.close()
    return skills


# Delete a user's skill using its database ID
def delete_skill(skill_id):
    connection = sqlite3.connect(DATABASE_PATH)
    cursor = connection.cursor()

    # Delete the skill that matches the given ID
    cursor.execute(
        "DELETE FROM my_skills WHERE id = ?",
        (skill_id,)
    )

    connection.commit()
    connection.close()


# Add a custom recognized skill
def add_custom_skill(skill_name):
    connection = sqlite3.connect(DATABASE_PATH)
    cursor = connection.cursor()

    cursor.execute(
        "INSERT INTO custom_skills (skill_name) VALUES (?)",
        (skill_name,)
    )

    connection.commit()
    connection.close()


# Retrieve all custom recognized skills
def get_custom_skills():
    connection = sqlite3.connect(DATABASE_PATH)
    cursor = connection.cursor()

    cursor.execute(
        "SELECT id, skill_name FROM custom_skills ORDER BY skill_name"
    )

    skills = cursor.fetchall()
    connection.close()

    return skills


# Delete a custom recognized skill
def delete_custom_skill(skill_id):
    connection = sqlite3.connect(DATABASE_PATH)
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM custom_skills WHERE id = ?",
        (skill_id,)
    )

    connection.commit()
    connection.close()





# Update an existing vacancy without changing its ID
def update_vacancy(vacancy_id, job_title, company, description):
    connection = sqlite3.connect(DATABASE_PATH)
    try:
        with connection:
            connection.execute(
                "UPDATE vacancies SET job_title = ?, company = ?, description = ? WHERE id = ?",
                (job_title, company, description, vacancy_id)
            )
    finally:
        connection.close()
