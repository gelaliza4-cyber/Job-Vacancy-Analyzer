import sys
from pathlib import Path

# Allow the tests to import files from the src folder
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from skill_analyzer import detect_skills, compare_skills, count_skill_frequency


# Test detection of predefined skills in a job description
def test_detect_skills():
    description = "We are looking for someone with Python and SQL experience."

    result = detect_skills(description)

    assert "Python" in result
    assert "SQL" in result


# Test matching and missing skills and the match percentage
def test_compare_skills():
    required_skills = ["Python", "SQL", "Docker", "Git"]
    my_skills = ["Python", "SQL", "Excel"]

    matching, missing, percentage = compare_skills(
        required_skills, my_skills
    )

    assert matching == ["Python", "SQL"]
    assert missing == ["Docker", "Git"]
    assert percentage == 50.0


# Test detection of custom skills alongside predefined skills
def test_custom_skill_detection():
    description = (
        "We are looking for someone with Python "
        "and Hyperspectral Microscopy experience."
    )

    custom_skills = ["Hyperspectral Microscopy"]

    result = detect_skills(description, custom_skills)

    assert "Python" in result
    assert "Hyperspectral Microscopy" in result


# Test how often skills appear across different job vacancies
def test_skill_frequency():
    vacancies = [
        (1, "Developer", "Company A", "Python and SQL"),
        (2, "Data Analyst", "Company B", "Python and Excel"),
        (3, "Engineer", "Company C", "Python and Docker")
    ]

    result = count_skill_frequency(vacancies)

    assert result["Python"] == 3
    assert result["SQL"] == 1
    assert result["Docker"] == 1


# Test a vacancy description without recognized skills
def test_no_skills_detected():
    description = "We are looking for a motivated employee."

    result = detect_skills(description)

    assert result == []


# Test skill detection regardless of capitalization
def test_case_insensitive_detection():
    description = "Experience with PYTHON and sql is required."

    result = detect_skills(description)

    assert "Python" in result
    assert "SQL" in result



