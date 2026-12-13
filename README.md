# Job Vacancy Analyzer

## Project Overview

Job Vacancy Analyzer is a desktop application developed in Python
to help job seekers identify commonly required professional skills
and compare job requirements with their own skills.

Users can store and manage job vacancies, identify skills mentioned
in job descriptions, and determine which required skills they
already possess and which are missing.

The application also provides an overview of skill demand across
saved vacancies, supporting users in identifying potential skill
gaps and professional development opportunities.

## Main Features

- **Job Vacancy Management:** Add, view, edit, and delete job
  vacancies, including their job title, company, and description.

- **Skill Detection:** Automatically identify predefined and custom
  recognized skills in job descriptions using keyword-based
  recognition.

- **Alternative Skill Names:** Recognize equivalent skill names,
  such as Excel and Microsoft Excel, and standardize them to
  prevent duplicate counting.

- **Skill Matching:** Compare required skills with personal skills
  and display matching skills, missing skills, and a match
  percentage.

- **My Profile:** Add and remove personal skills used for vacancy
  matching.

- **Custom Skill Recognition:** Extend the recognized skill
  collection by adding or removing custom skills.

- **Job Market Insights:** Display skill frequencies across saved
  vacancies through a table and horizontal bar chart.

- **Input Validation:** Prevent incomplete vacancy submissions
  and duplicate entries through application-level validation.

- **Persistent Data Storage:** Store vacancies, personal skills,
  and custom recognized skills locally in an SQLite database.

## Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Application logic and data processing |
| Tkinter | Graphical user interface |
| SQLite | Persistent local data storage |
| Matplotlib | Skill frequency visualization |
| Regular expressions | Keyword-based skill detection |
| pytest | Automated software testing |
| Git and GitHub | Version control and source code management |

The final application was tested using Python 3.13.9 on Windows.

## Project Structure

```text
Job_Vacancy_Analyzer/
├── src/
│   ├── main.py
│   ├── database.py
│   └── skill_analyzer.py
├── tests/
│   ├── test_skill_analyzer.py
│   └── test_database.py
├── requirements.txt
└── README.md
```

- `main.py`: Graphical user interface and coordination of
  application functionality.
- `database.py`: Database initialization and operations for
  vacancies, personal skills, and custom skills.
- `skill_analyzer.py`: Skill detection, skill matching, frequency
  analysis, and chart generation.
- `test_skill_analyzer.py`: Automated tests for analytical
  functionality.
- `test_database.py`: Automated tests for database functionality.
- `requirements.txt`: Required Python packages.

## Installation

### Prerequisites

- Python 3.13 recommended
- pip
- Tkinter support

### Setup

1. Download or clone the GitHub repository.
2. Open a terminal in the main project folder.
3. Create a Python virtual environment:

   ```bash
   python -m venv .venv
   ```

4. Activate the virtual environment.

   Windows PowerShell:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

   macOS or Linux:

   ```bash
   source .venv/bin/activate
   ```

5. Install the required packages:

   ```bash
   python -m pip install -r requirements.txt
   ```

## Running the Application

From the main project folder, execute:

```bash
python src/main.py
```

The application automatically initializes a local SQLite database
called `vacancies.db` if it does not already exist.

No external database server, API key, or internet connection is
required to use the installed application.

## Using the Application

### Job Vacancies

1. Open the Job Vacancies tab.
2. Select Add Vacancy.
3. Enter the job title, company, and job description.
4. Save the vacancy.
5. Select a saved vacancy to display its skill match analysis.
6. Use View/Edit Vacancy to view or modify the saved information.
7. Use Delete Vacancy to remove a vacancy.

### My Profile

Add or remove personal skills in the My Profile tab.

These skills are compared with the skills detected in saved
vacancies to determine matching skills, missing skills, and
the match percentage.

### Custom Skill Recognition

Add professional skills that are not included in the predefined
skill collection.

Custom recognized skills are included in skill detection and
frequency analysis.

### Job Market Insights

View the frequency table and bar chart to identify the most
frequently required skills across saved vacancies.

Each detected skill is counted once per vacancy, regardless of
how many times it appears in the job description.

## Skill Matching

The application uses keyword-based recognition to identify skills
in job descriptions.

Skill detection is case-insensitive and supports predefined
alternative skill names. Longer skill names are checked first
to reduce overlapping matches.

The match percentage is calculated as follows:

```text
Match percentage = (Matching skills / Required skills) × 100
```

If no recognized required skills are detected, the interface
indicates that a match percentage is not applicable.

## Data Storage

The application uses SQLite to store information locally.

The database contains three tables:

| Table | Stored information |
|-------|--------------------|
| vacancies | Job titles, companies, and descriptions |
| my_skills | Personal skills |
| custom_skills | Additional recognized skills |

Unique constraints prevent identical duplicate entries in the
personal and custom skill tables.

Parameterized SQL statements are used for database operations.

Stored information remains available after closing and reopening
the application.

## Testing

Automated tests were implemented using pytest to verify the
analytical and database functionality of the application.

Run all automated tests from the main project folder:

```bash
python -m pytest -v
```

### Automated Test Results

| Test category | Tests | Passed |
|---------------|-------|--------|
| Analytical functionality | 16 | 16 |
| Database functionality | 12 | 12 |
| Total | 28 | 28 |

The final test execution completed successfully with all
28 automated tests passing.

### Analytical Testing

The analytical tests cover:

- Predefined skill detection
- Custom skill detection
- Case-insensitive recognition
- Alternative skill name recognition
- Skill matching and percentage calculation
- Overlapping skill names
- Partial-word matching
- Repeated skill mentions
- Skill frequency calculation
- Empty vacancy collections
- Empty personal and required skill collections

### Database Testing

The database tests cover:

- Automatic database initialization
- Vacancy insertion and retrieval
- Vacancy editing and deletion
- Data persistence
- Personal skill insertion and deletion
- Custom skill insertion and deletion
- Rejection of duplicate skill entries

Database tests use isolated temporary SQLite databases to avoid
modifying existing application data.

### Manual Testing

Manual functional testing was performed to verify:

- Vacancy creation, viewing, editing, and deletion
- Input validation and duplicate prevention
- Personal skill management
- Custom skill management
- Updating of skill matching results
- Updating of skill frequency tables and charts
- Data persistence after restarting the application

## Limitations

- Job vacancies must be entered manually.
- Skill detection depends on predefined and custom skill names.
- Keyword-based recognition does not interpret the full semantic
  context of job descriptions.
- Alternative skill names are recognized only when supported by
  the application's recognition rules.
- Job market insights are limited to the vacancies saved by the
  user and do not represent the entire labour market.
- The match percentage reflects recognized skill overlap rather
  than overall suitability for a job.

## Potential Future Improvements

- Import job vacancies from external files.
- Introduce more advanced natural language processing.
- Distinguish mandatory skills from preferred skills.
- Include skill proficiency and professional experience.
- Provide filtering and comparison of vacancy categories.
- Support exporting analytical results.
- Develop a mobile version to improve accessibility and portability.

These improvements are outside the scope of the current
implementation.