import sys
import sqlite3
import shutil
import importlib.util
from pathlib import Path

import pytest

# Locate the original database module
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))


# Create an isolated database for each test
@pytest.fixture
def test_db(tmp_path):
    source_file = (
        Path(__file__).resolve().parent.parent
        / "src"
        / "database.py"
    )

    # Copy the database module into a temporary project folder
    temporary_src = tmp_path / "src"
    temporary_src.mkdir()

    temporary_module = temporary_src / "database.py"
    shutil.copyfile(source_file, temporary_module)

    # Load the copied module instead of the original module
    spec = importlib.util.spec_from_file_location(
        "temporary_database",
        temporary_module
    )

    database = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(database)

    # Ensure that the tests use the temporary database
    assert database.DATABASE_PATH == tmp_path / "vacancies.db"

    return database


# Test automatic creation of the database tables
def test_database_initialization(test_db):
    connection = sqlite3.connect(test_db.DATABASE_PATH)

    try:
        tables = connection.execute(
            "SELECT name FROM sqlite_master WHERE type = 'table'"
        ).fetchall()
    finally:
        connection.close()

    table_names = {table[0] for table in tables}

    assert "vacancies" in table_names
    assert "my_skills" in table_names
    assert "custom_skills" in table_names


# Test insertion of a new vacancy
def test_add_vacancy(test_db):
    test_db.add_vacancy(
        "Data Analyst",
        "Company A",
        "Python and SQL"
    )

    vacancies = test_db.get_vacancies()

    assert len(vacancies) == 1
    assert vacancies[0][1:] == (
        "Data Analyst",
        "Company A",
        "Python and SQL"
    )


# Test retrieval of multiple vacancies
def test_get_vacancies(test_db):
    test_db.add_vacancy(
        "Developer", "Company A", "Python"
    )

    test_db.add_vacancy(
        "Analyst", "Company B", "SQL"
    )

    vacancies = test_db.get_vacancies()

    assert len(vacancies) == 2

    titles = {vacancy[1] for vacancy in vacancies}

    assert titles == {"Developer", "Analyst"}


# Test updating an existing vacancy
def test_update_vacancy(test_db):
    test_db.add_vacancy(
        "Junior Analyst",
        "Company A",
        "Python"
    )

    vacancy_id = test_db.get_vacancies()[0][0]

    test_db.update_vacancy(
        vacancy_id,
        "Data Analyst",
        "Company B",
        "Python, SQL and Power BI"
    )

    vacancies = test_db.get_vacancies()

    assert len(vacancies) == 1
    assert vacancies[0] == (
        vacancy_id,
        "Data Analyst",
        "Company B",
        "Python, SQL and Power BI"
    )


# Test deletion of the selected vacancy
def test_delete_vacancy(test_db):
    test_db.add_vacancy(
        "Developer", "Company A", "Python"
    )

    test_db.add_vacancy(
        "Analyst", "Company B", "SQL"
    )

    vacancies = test_db.get_vacancies()

    vacancy_id = next(
        vacancy[0]
        for vacancy in vacancies
        if vacancy[1] == "Developer"
    )

    test_db.delete_vacancy(vacancy_id)

    remaining = test_db.get_vacancies()

    assert len(remaining) == 1
    assert remaining[0][1] == "Analyst"


# Test persistence after opening a new database connection
def test_database_persistence(test_db):
    test_db.add_vacancy(
        "Data Analyst",
        "Company A",
        "Python and SQL"
    )

    connection = sqlite3.connect(test_db.DATABASE_PATH)

    try:
        result = connection.execute(
            "SELECT job_title, company, description FROM vacancies"
        ).fetchall()
    finally:
        connection.close()

    assert result == [
        ("Data Analyst", "Company A", "Python and SQL")
    ]


# Test insertion of a personal skill
def test_add_personal_skill(test_db):
    test_db.add_skill("Python")

    skills = test_db.get_my_skills()

    assert len(skills) == 1
    assert skills[0][1] == "Python"


# Test deletion of a personal skill
def test_delete_personal_skill(test_db):
    test_db.add_skill("Python")

    skill_id = test_db.get_my_skills()[0][0]

    test_db.delete_skill(skill_id)

    assert test_db.get_my_skills() == []


# Test rejection of duplicate personal skills
def test_duplicate_personal_skill(test_db):
    test_db.add_skill("Python")

    with pytest.raises(sqlite3.IntegrityError):
        test_db.add_skill("Python")

    skills = test_db.get_my_skills()

    assert len(skills) == 1
    assert skills[0][1] == "Python"


# Test insertion of a custom recognized skill
def test_add_custom_skill(test_db):
    test_db.add_custom_skill("Quantum Imaging")

    skills = test_db.get_custom_skills()

    assert len(skills) == 1
    assert skills[0][1] == "Quantum Imaging"


# Test deletion of a custom recognized skill
def test_delete_custom_skill(test_db):
    test_db.add_custom_skill("Quantum Imaging")

    skill_id = test_db.get_custom_skills()[0][0]

    test_db.delete_custom_skill(skill_id)

    assert test_db.get_custom_skills() == []


# Test rejection of duplicate custom skills
def test_duplicate_custom_skill(test_db):
    test_db.add_custom_skill("Quantum Imaging")

    with pytest.raises(sqlite3.IntegrityError):
        test_db.add_custom_skill("Quantum Imaging")

    skills = test_db.get_custom_skills()

    assert len(skills) == 1
    assert skills[0][1] == "Quantum Imaging"