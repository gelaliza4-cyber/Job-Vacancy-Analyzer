# Job Vacancy Analyzer

## Project Overview

Job Vacancy Analyzer is a desktop application developed in Python. It allows users to save job vacancies and compare the required skills with their own skills.

The application identifies skills mentioned in job descriptions and shows which skills the user already has and which are missing. It also provides an overview of the most frequently required skills across the saved vacancies.

## Main Features

- **Job Vacancies:** Users can add, view, and delete job vacancies.
- **Skill Detection:** The application detects recognized skills in job descriptions.
- **Skill Matching:** Required skills are compared with the user's skills, and a match percentage is calculated.
- **My Profile:** Users can add and remove their personal skills.
- **Custom Skill Recognition:** Users can add skills that are not yet recognized by the application.
- **Job Market Insights:** A table and bar chart show how often skills appear in saved vacancies.
- **Data Storage:** Vacancies and skills are stored locally in an SQLite database.

## Technologies Used

- **Python:** Main programming language
- **Tkinter:** User interface
- **SQLite:** Database for storing vacancies and skills
- **Matplotlib:** Bar chart visualization
- **pytest:** Automated testing

## Installation

1. Install Python.
2. Download the project folder.
3. Open a terminal in the main project folder.
4. Install the required packages:

   ```bash
   python -m pip install -r requirements.txt
   ```

## Running the Application

To start the application, run the following command from the main project folder:

```bash
python src/main.py
```

The application uses a local SQLite database called `vacancies.db` to store the data.

## Testing

Automated tests were created using pytest to check whether skill detection, skill matching, custom skill recognition, and skill frequency counting work correctly.

The tests can be run using:

```bash
python -m pytest tests/ -v
```

## Limitations

- Job vacancies have to be entered manually.
- The application recognizes skills based on predefined and custom skill names rather than AI.
- Skills that are not recognized by the application will not be detected unless they are added to the skill recognition system.
- The application works locally and does not require an internet connection.