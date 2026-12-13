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

# Test recognition of alternative skill names
def test_skill_alias_detection():
    description = "Experience with Excel, Azure and JS is required."

    result = detect_skills(description)

    assert "Microsoft Excel" in result
    assert "Microsoft Azure" in result
    assert "JavaScript" in result
    assert "Excel" not in result
    assert "Azure" not in result
    assert "JS" not in result


# Test matching between standard and alternative skill names
def test_alias_matching():
    required_skills = ["Microsoft Excel", "Microsoft Azure"]
    my_skills = ["Excel", "Azure"]

    matching, missing, percentage = compare_skills(
        required_skills, my_skills
    )

    assert matching == required_skills
    assert missing == []
    assert percentage == 100.0


# Test that overlapping skill names are not counted separately
def test_overlapping_skill_names():
    description = "Experience with JavaScript and React Native."

    result = detect_skills(description)

    assert "JavaScript" in result
    assert "React Native" in result
    assert "Java" not in result
    assert "React" not in result


# Test that partial words do not produce false skill matches
def test_partial_word_detection():
    description = "The employee must be trustworthy and digital."

    result = detect_skills(description)

    assert "Rust" not in result
    assert "Git" not in result


# Test that repeated skill mentions are counted only once
def test_repeated_skill_frequency():
    vacancies = [
        (1, "Developer", "Company A", "Python, Python and SQL"),
        (2, "Analyst", "Company B", "Python and Python")
    ]

    result = count_skill_frequency(vacancies)

    assert result["Python"] == 2
    assert result["SQL"] == 1


# Test that alternative names do not inflate skill frequency
def test_alias_frequency():
    vacancies = [
        (1, "Analyst", "Company A", "Excel and Microsoft Excel"),
        (2, "Analyst", "Company B", "MS Excel")
    ]

    result = count_skill_frequency(vacancies)

    assert result["Microsoft Excel"] == 2
    assert "Excel" not in result
    assert "MS Excel" not in result


# Test matching when no required skills are detected
def test_empty_required_skills():
    matching, missing, percentage = compare_skills(
        [], ["Python", "SQL"]
    )

    assert matching == []
    assert missing == []
    assert percentage == 0


# Test matching when the user has no personal skills
def test_empty_personal_skills():
    required_skills = ["Python", "SQL"]

    matching, missing, percentage = compare_skills(
        required_skills, []
    )

    assert matching == []
    assert missing == required_skills
    assert percentage == 0


# Test frequency analysis when no vacancies exist
def test_empty_vacancies():
    result = count_skill_frequency([])

    assert result == {}


# Test custom skills in the frequency analysis
def test_custom_skill_frequency():
    vacancies = [
        (1, "Researcher", "Company A", "Quantum Imaging and Python"),
        (2, "Researcher", "Company B", "Quantum Imaging")
    ]

    result = count_skill_frequency(
        vacancies, ["Quantum Imaging"]
    )

    assert result["Quantum Imaging"] == 2
    assert result["Python"] == 1



