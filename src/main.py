import tkinter as tk
from tkinter import ttk, messagebox
from database import (
    add_vacancy,
    update_vacancy,
    get_vacancies,
    delete_vacancy,
    add_skill,
    get_my_skills,
    delete_skill,
    add_custom_skill,
    get_custom_skills,
    delete_custom_skill
)

from skill_analyzer import (
    DEFAULT_SKILLS,
    SKILL_ALIASES,
    detect_skills,
    compare_skills,
    count_skill_frequency,
    create_skill_chart
)
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


# Create the main application window
root = tk.Tk()


# Application colors
NAVY = "#193653"
BLUE = "#24558A"
LIGHT_BLUE = "#E8F1F9"
BACKGROUND = "#F5F7FA"

# Configure the application theme
style = ttk.Style()
style.theme_use("clam")

root.configure(bg=BACKGROUND)

# Style the navigation tabs
style.configure(
    "TNotebook",
    background=BACKGROUND,
    borderwidth=0
)

style.configure(
    "TNotebook.Tab",
    font=("Segoe UI", 11),
    padding=(22, 12),
    background=LIGHT_BLUE,
    foreground=NAVY
)

style.map(
    "TNotebook.Tab",
    background=[("selected", BLUE)],
    foreground=[("selected", "white")]
)


# Light background for the application tabs
style.configure(
    "TFrame",
    background=BACKGROUND
)

style.configure(
    "TLabelframe",
    background=BACKGROUND
)

style.configure(
    "TLabelframe.Label",
    background=BACKGROUND,
    foreground=NAVY,
    font=("Segoe UI", 10, "bold")
)

# Main action buttons
style.configure(
    "Primary.TButton",
    font=("Segoe UI", 10, "bold"),
    padding=(14, 9),
    background=BLUE,
    foreground="white",
    borderwidth=0
)

style.map(
    "Primary.TButton",
    background=[("active", NAVY)]
)

# Delete buttons
style.configure(
    "Danger.TButton",
    font=("Segoe UI", 10),
    padding=(14, 9),
    background="#FCE8E8",
    foreground="#A52A2A",
    borderwidth=0
)

style.map(
    "Danger.TButton",
    background=[("active", "#F5CACA")]
)


# Style the vacancy table
style.configure(
    "Vacancies.Treeview",
    font=("Segoe UI", 10),
    rowheight=34,
    background="white",
    foreground=NAVY,
    fieldbackground="white",
    borderwidth=0
)

style.map(
    "Vacancies.Treeview",
    background=[("selected", BLUE)],
    foreground=[("selected", "white")]
)

# Style the table headings
style.configure(
    "Vacancies.Treeview.Heading",
    font=("Segoe UI", 10, "bold"),
    background=NAVY,
    foreground="white",
    padding=(10, 10),
    relief="flat"
)

style.map(
    "Vacancies.Treeview.Heading",
    background=[("active", BLUE)]
)


# Style the skill match progress bar
style.configure(
    "Match.Horizontal.TProgressbar",
    troughcolor="#DFEAF4",
    background=BLUE,
    borderwidth=0,
    thickness=18
)

style="Match.Horizontal.TProgressbar"


# Style labels to match the application background
ttk.Style().configure(
    "TLabel",
    background=BACKGROUND,
    foreground=NAVY,
    font=("Segoe UI", 10)
)


# Style the My Skills table
ttk.Style().configure(
    "Skills.Treeview",
    font=("Segoe UI", 10),
    rowheight=34,
    background="white",
    foreground=NAVY,
    fieldbackground="white",
    borderwidth=0
)

ttk.Style().map(
    "Skills.Treeview",
    background=[("selected", BLUE)],
    foreground=[("selected", "white")]
)

# Style the table heading
ttk.Style().configure(
    "Skills.Treeview.Heading",
    font=("Segoe UI", 10, "bold"),
    background=NAVY,
    foreground="white",
    padding=(10, 10),
    relief="flat"
)

ttk.Style().map(
    "Skills.Treeview.Heading",
    background=[("active", BLUE)]
)


# Style the Skill Frequency table
ttk.Style().configure(
    "Frequency.Treeview",
    font=("Segoe UI", 10),
    rowheight=34,
    background="white",
    foreground=NAVY,
    fieldbackground="white",
    borderwidth=0
)

ttk.Style().map(
    "Frequency.Treeview",
    background=[("selected", BLUE)],
    foreground=[("selected", "white")]
)

# Style the table headings
ttk.Style().configure(
    "Frequency.Treeview.Heading",
    font=("Segoe UI", 10, "bold"),
    background=NAVY,
    foreground="white",
    padding=(10, 10),
    relief="flat"
)

ttk.Style().map(
    "Frequency.Treeview.Heading",
    background=[("active", BLUE)]
)


# Set the window title
root.title("Job Vacancy Analyzer")

# Set the window size (width x height)
root.geometry("1200x750")

# Create a notebook to hold the tabs
notebook = ttk.Notebook(root)

# Make the notebook fill the window
notebook.pack(fill="both", expand=True)


# Create a frame for each tab
vacancies_tab = ttk.Frame(notebook)
analysis_tab = ttk.Frame(notebook)
skills_tab = ttk.Frame(notebook)

# Add the frames as tabs
notebook.add(vacancies_tab, text="  💼 Job Vacancies  ")
notebook.add(analysis_tab, text="  📊 Job Market Insights  ")
notebook.add(skills_tab, text="  👤 My Profile  ")


notebook.pack(fill="both", expand=True)


# Collect all recognized skills
all_recognized_skills = set()

for skills in DEFAULT_SKILLS.values():
    all_recognized_skills.update(skills)

# Remove alternative names that are already included
for alternatives in SKILL_ALIASES.values():
    for alternative in alternatives:
        all_recognized_skills.discard(alternative)


# Create a separate window for managing skill recognition
skill_management_window = tk.Toplevel(root)
skill_management_window.title("Manage Skill Recognition")
skill_management_window.geometry("600x650")

# Hide the window until the user opens it
skill_management_window.withdraw()


# Open the skill management window
def open_skill_management():
    skill_management_window.deiconify()
    skill_management_window.lift()


# Hide the window instead of destroying it
def close_skill_management():
    skill_management_window.withdraw()


# Handle the window's X button
skill_management_window.protocol(
    "WM_DELETE_WINDOW",
    close_skill_management
)


# Button in My Profile
manage_skills_button = ttk.Button(
    skills_tab,
    text="⚙ Manage Skill Recognition",
    command=open_skill_management,
    style="Primary.TButton"
)


# Recognized skills section
recognized_skills_frame = ttk.LabelFrame(
    skill_management_window,
    text="Recognized Skills",
    padding=10
)
recognized_skills_frame.pack(
    fill="x",
    padx=20,
    pady=10
)


# Explain the purpose of the recognized skills section
recognized_skills_description = ttk.Label(
    recognized_skills_frame,
    text="Search the skills the application already recognizes."
)
recognized_skills_description.pack(pady=(0, 10))


# Search box
skill_search_var = tk.StringVar()

skill_search_entry = ttk.Entry(
    recognized_skills_frame,
    textvariable=skill_search_var,
    width=40
)
skill_search_entry.pack(pady=5)

# Label for the search field
search_label = ttk.Label(
    recognized_skills_frame,
    text="Search recognized skills",
    font=("Arial", 9)
)
search_label.pack(before=skill_search_entry, pady=(0, 3))


# List of recognized skills
recognized_skills_listbox = tk.Listbox(
    recognized_skills_frame,
    height=8,
    width=45
)
recognized_skills_listbox.pack(
    fill="x",
    padx=5,
    pady=5
)

# Display the predefined skills
def filter_recognized_skills(*args):
    search_text = skill_search_var.get().strip().lower()

    # Clear the current list
    recognized_skills_listbox.delete(0, tk.END)

    # Check each recognized skill
    for skill in sorted(all_recognized_skills):

        # Include the standard name and alternative names
        names_to_check = [skill] + SKILL_ALIASES.get(skill, [])

        # Check whether the search matches any of these names
        if any(search_text in name.lower() for name in names_to_check):
            recognized_skills_listbox.insert(tk.END, skill)


# Update the list whenever the user types
skill_search_var.trace_add("write", filter_recognized_skills)

# Display all skills when the application starts
filter_recognized_skills()


# Custom recognized skills section
custom_skills_frame = ttk.LabelFrame(
    skill_management_window,
    text="Add New Recognized Skills",
    padding=10
)
custom_skills_frame.pack(
    fill="x",
    padx=20,
    pady=10
)


# Explain what custom recognized skills are
custom_skills_description = ttk.Label(
    custom_skills_frame,
    text="Add skills that the application should detect in job descriptions.",
    wraplength=500
)
custom_skills_description.pack(pady=(0, 10))


# Label for entering a new recognized skill
custom_skill_label = ttk.Label(
    custom_skills_frame,
    text="New skill name:"
)
custom_skill_label.pack(pady=(0, 5))


# Input field for a new custom skill
custom_skill_entry = ttk.Entry(
    custom_skills_frame,
    width=35
)
custom_skill_entry.pack(pady=5)


# Save a new custom recognized skill
def save_custom_skill():
    skill_name = custom_skill_entry.get().strip()

    # Check whether the input is empty
    if not skill_name:
        messagebox.showwarning(
            "Missing Skill",
            "Please enter a skill."
        )
        return

    # Check whether the skill is already recognized
    if skill_name.lower() in {
        skill.lower() for skill in all_recognized_skills
    }:
        messagebox.showwarning(
            "Duplicate Skill",
            "This skill is already recognized."
        )
        return

    # Check whether the custom skill already exists
    existing_skills = get_custom_skills()

    for skill in existing_skills:
        if skill[1].lower() == skill_name.lower():
            messagebox.showwarning(
                "Duplicate Skill",
                "This custom skill already exists."
            )
            return

    # Save the skill in the database
    add_custom_skill(skill_name)

    # Display the new skill in the list
    custom_skills_listbox.insert(tk.END, skill_name)

    # Clear the input field
    custom_skill_entry.delete(0, tk.END)
     
    # Refresh the skill analysis
    load_skill_frequencies()
    display_skill_chart()

    # Refresh the selected vacancy's match percentage
    refresh_selected_vacancy()

    messagebox.showinfo(
        "Success",
        "Custom skill added successfully!"
    )


# Add button
add_custom_skill_button = ttk.Button(
    custom_skills_frame,
    text="Add Custom Skill",
    command=save_custom_skill
)
add_custom_skill_button.pack(pady=5)


# List of custom recognized skills
custom_skills_listbox = tk.Listbox(
    custom_skills_frame,
    height=5,
    width=45
)
custom_skills_listbox.pack(
    fill="x",
    padx=5,
    pady=5
)


# Load saved custom skills into the list
def load_custom_skills():
    # Clear the current list
    custom_skills_listbox.delete(0, tk.END)

    # Retrieve custom skills from the database
    custom_skills = get_custom_skills()

    # Display each saved custom skill
    for skill in custom_skills:
        custom_skills_listbox.insert(tk.END, skill[1])


# Display saved custom skills when the application starts
load_custom_skills()


# Remove a custom recognized skill
def remove_custom_skill():
    selected = custom_skills_listbox.curselection()

    # Check whether a skill is selected
    if not selected:
        messagebox.showwarning(
            "No Selection",
            "Please select a custom skill to remove."
        )
        return

    # Get the selected skill name
    skill_name = custom_skills_listbox.get(selected[0])

    # Find the skill in the database
    for skill in get_custom_skills():
        if skill[1] == skill_name:
            skill_id = skill[0]
            break
    else:
        messagebox.showerror(
            "Error",
            "The selected skill could not be found."
        )
        return

    # Confirm deletion
    confirm = messagebox.askyesno(
        "Remove Skill",
        f"Are you sure you want to remove '{skill_name}'?"
    )

    if not confirm:
        return

    # Delete the skill from the database
    delete_custom_skill(skill_id)

    # Remove it from the displayed list
    custom_skills_listbox.delete(selected[0])

    # Refresh the personal skills dropdown
    skill_entry["values"] = get_available_skills()

    # Refresh the skill analysis after deletion
    load_skill_frequencies()
    display_skill_chart()

    # Refresh the selected vacancy's match percentage
    refresh_selected_vacancy()

 
# Button to delete a custom recognized skill
delete_custom_skill_button = ttk.Button(
    custom_skills_frame,
    text="Delete Custom Skill",
    command=remove_custom_skill
)
delete_custom_skill_button.pack(pady=5)


# Heading for the Skill Analysis tab
analysis_heading = ttk.Label(
    analysis_tab,
    text="Skill Frequency Analysis",
    font=("Arial", 16, "bold")
)
analysis_heading.pack(pady=20)


# Create a container for the table and chart
analysis_content = ttk.Frame(analysis_tab)
analysis_content.pack(
    fill="both",
    expand=True,
    padx=20,
    pady=10
)


# Create the frequency table on the left
frequency_table = ttk.Treeview(
    analysis_content,
    columns=("Skill", "Vacancies"),
    show="headings",
    height=15,
    style="Frequency.Treeview"
)


# Set the column headings
frequency_table.heading("Skill", text="Skill")
frequency_table.heading("Vacancies", text="Number of Vacancies")


# Set the column widths
frequency_table.column(
    "Skill",
    width=190,
    minwidth=190,
    stretch=False
)

frequency_table.column(
    "Vacancies",
    width=190,
    minwidth=190,
    stretch=False
)

frequency_table.pack(
    side="left",
    fill="y",
    padx=(15, 20),
    pady=10
)


# Configure alternating row colors
frequency_table.tag_configure("even", background="#FFFFFF")
frequency_table.tag_configure("odd", background="#EDF3F9")


# Create a frame for the bar chart on the right
chart_frame = ttk.Frame(analysis_content)
chart_frame.pack(
    side="right",
    fill="both",
    expand=True,
    padx=(10, 0)
)


# Load skill frequencies into the table
def load_skill_frequencies():
    # Clear existing rows
    for item in frequency_table.get_children():
        frequency_table.delete(item)

    # Retrieve all saved vacancies
    vacancies = get_vacancies()
    
    # Retrieve custom recognized skills
    custom_skills = [
        skill[1] for skill in get_custom_skills()
    ]

    # Count predefined and custom skills
    skill_counts = count_skill_frequency(
        vacancies,
        custom_skills
    )


    # Sort skills from most frequent to least frequent
    sorted_skills = sorted(
        skill_counts.items(),
        key=lambda item: item[1],
        reverse=True
    ) 

    # Display the sorted skills
    for index, (skill, count) in enumerate(sorted_skills):
        row_color = "even" if index % 2 == 0 else "odd"

        frequency_table.insert(
            "",
            "end",
            values=(skill, count),
            tags=(row_color,)
        )


def display_skill_chart():
    vacancies = get_vacancies()

    # Retrieve custom recognized skills
    custom_skills = [
        skill[1] for skill in get_custom_skills()
    ]

    # Count predefined and custom skills
    skill_counts = count_skill_frequency(
        vacancies,
        custom_skills
    )

    # Clear the previous chart
    for widget in chart_frame.winfo_children():
        widget.destroy()

    # Create a scrollable area
    scroll_canvas = tk.Canvas(chart_frame, highlightthickness=0)
    scrollbar = ttk.Scrollbar(
        chart_frame,
        orient="vertical",
        command=scroll_canvas.yview
    )

    scroll_canvas.configure(yscrollcommand=scrollbar.set)

    scrollbar.pack(side="right", fill="y")
    scroll_canvas.pack(side="left", fill="both", expand=True)

    # Create the chart
    fig = create_skill_chart(skill_counts)

    # Embed the chart inside the scrollable area
    chart_canvas = FigureCanvasTkAgg(fig, master=scroll_canvas)
    chart_canvas.draw()

    chart_widget = chart_canvas.get_tk_widget()

    scroll_canvas.create_window(
        (0, 0),
        window=chart_widget,
        anchor="nw"
    )

    # Update the scrollable region
    chart_widget.update_idletasks()
    scroll_canvas.configure(
        scrollregion=scroll_canvas.bbox("all")
    )

    # Close the old Matplotlib figure when refreshing
    import matplotlib.pyplot as plt
    plt.close(fig)


# Load frequencies when the application starts
load_skill_frequencies()
display_skill_chart()


# Open a new window to enter a job vacancy
def open_add_vacancy(vacancy=None):
    # Create a popup window
    popup = tk.Toplevel(root)

    # Set the popup title
    popup.title("View / Edit Vacancy" if vacancy else "Add Vacancy")
    popup.transient(root)
    popup.grab_set()

    # Set the popup size
    popup.geometry("650x650")

    # Create a label for the job title
    job_title_label = ttk.Label(popup, text="Job Title")

    # Position the label inside the popup
    job_title_label.pack(anchor="w", padx=20, pady=(20, 5))

    # Create an input field for the job title
    job_title_entry = ttk.Entry(popup)

    # Position the input field
    job_title_entry.pack(fill="x", padx=20)

    # Create a label for the company name
    company_label = ttk.Label(popup, text="Company Name")

    # Position the label inside the popup
    company_label.pack(anchor="w", padx=20, pady=(15, 5))

    # Create an input field for the company name
    company_entry = ttk.Entry(popup)

    # Position the input field
    company_entry.pack(fill="x", padx=20)

    # Create a label for the job description
    description_label = ttk.Label(popup, text="Job Description")

    # Position the label inside the popup
    description_label.pack(anchor="w", padx=20, pady=(15, 5))

    # Create a frame to hold the text field and scrollbar
    description_frame = ttk.Frame(popup)
    description_frame.pack(fill="both", expand=True, padx=20, pady=(0, 20))

    # Create the job description text field
    description_text = tk.Text(description_frame, height=10, wrap="word")
    description_text.pack(side="left", fill="both", expand=True)

    # Create a vertical scrollbar
    scrollbar = ttk.Scrollbar(description_frame, orient="vertical")
    scrollbar.pack(side="right", fill="y")

    # Connect the scrollbar to the text field
    description_text.config(yscrollcommand=scrollbar.set)
    scrollbar.config(command=description_text.yview)

    
    # Populate the form when editing an existing vacancy
    if vacancy:
        job_title_entry.insert(0, vacancy[1])
        company_entry.insert(0, vacancy[2])
        description_text.insert("1.0", vacancy[3])

    # Save the information entered by the user
    def save_vacancy():
        job_title = job_title_entry.get().strip()
        company = company_entry.get().strip()
        description = description_text.get("1.0", "end-1c").strip()

        # Check whether any field is empty
        if not job_title or not company or not description:
            messagebox.showerror(
                "Missing Information",
                "Please fill in all fields.",
                parent=popup
            )
            return

        # Check whether the vacancy already exists
        existing_vacancies = get_vacancies()

        for existing in existing_vacancies:
            if vacancy and existing[0] == vacancy[0]:
                continue
            if (
                existing[1].strip().lower() == job_title.lower()
                and existing[2].strip().lower() == company.lower()
                and existing[3].strip().lower() == description.lower()
            ):
                messagebox.showwarning(
                    "Duplicate Vacancy",
                    "This vacancy already exists.",
                    parent=popup
                )
                return

        # Insert the vacancy into the database
        if vacancy:
            update_vacancy(vacancy[0], job_title, company, description)
        else:
            add_vacancy(job_title, company, description)

        # Refresh the vacancies table
        load_vacancies()

        # Refresh the skill frequency table
        load_skill_frequencies()

        # Refresh the bar chart
        display_skill_chart()

        if vacancy:
            vacancies_table.selection_set(str(vacancy[0]))
            refresh_selected_vacancy()
        else:
            skills_label.config(text="Select a vacancy to view its skill match.")
            match_progress["value"] = 0
            match_percentage_label.config(text="Match: —")

        popup.destroy()


    # Create the Save Vacancy button
    save_button = ttk.Button(
        popup,
        text="Save Changes" if vacancy else "Save",
        command=save_vacancy
    )

    # Position the button
    save_button.pack(pady=(0, 5))
    ttk.Button(popup, text="Cancel", command=popup.destroy).pack(pady=(0, 15))


# Short introduction for the Job Vacancies tab
vacancies_description = ttk.Label(
    vacancies_tab,
    text="Add job vacancies, identify the most frequently required skills, and compare them with your own.",
    font=("Segoe UI", 10),
    foreground=NAVY,
    anchor="center"
)

vacancies_description.pack(
    fill="x",
    padx=40,
    pady=(18, 0)
)


# Create a button to add a new vacancy
add_button = ttk.Button(
    vacancies_tab,
    text="＋ Add Vacancy",
    command=open_add_vacancy,
    style="Primary.TButton"
)


# Position the button at the top-right of the Vacancies tab
add_button.pack(anchor="ne", padx=20, pady=20)


# Create a table to display saved vacancies
vacancies_table = ttk.Treeview(
    vacancies_tab,
    columns=("Job Title", "Company"),
    show="headings",
    height=9,
    selectmode="browse",
    style="Vacancies.Treeview"
)

# Alternate row colors
vacancies_table.tag_configure(
    "even",
    background="#FFFFFF"
)

vacancies_table.tag_configure(
    "odd",
    background="#EDF3F9"
)


# Set the column headings
vacancies_table.heading("Job Title", text="Job Title")
vacancies_table.heading("Company", text="Company")

# Position the table inside the Vacancies tab



# Display saved vacancies in the table
def load_vacancies():
    # Remove existing rows from the visual table
    for item in vacancies_table.get_children():
        vacancies_table.delete(item)

    # Retrieve saved vacancies from SQLite
    vacancies = get_vacancies()

    # Display each vacancy
    for index, vacancy in enumerate(vacancies):
        row_color = "even" if index % 2 == 0 else "odd"

        vacancies_table.insert(
            "",
            "end",
            iid=str(vacancy[0]),
            values=(vacancy[1], vacancy[2]),
            tags=(row_color,)
    )



# Delete the selected vacancy
def remove_selected_vacancy():
    # Get the selected row
    selected = vacancies_table.selection()

    # Check whether a row is selected
    if not selected:
        messagebox.showwarning(
            "No Selection",
            "Please select a vacancy to delete."
        )
        return

    # Get the ID of the selected vacancy
    vacancy_id = selected[0]

    # Ask the user to confirm deletion
    confirm = messagebox.askyesno(
        "Confirm Deletion",
        "Are you sure you want to delete this vacancy?"
    )

    if confirm:
        # Delete the vacancy from SQLite
        delete_vacancy(vacancy_id)

        # Refresh the vacancies table
        load_vacancies()

        # Refresh the skill frequency table
        load_skill_frequencies()

        # Refresh the bar chart
        display_skill_chart()

        # Reset the skill matching information
        skills_label.config(
            text="Select a vacancy to view its skill match."
        )

        # Reset the match progress bar
        match_progress["value"] = 0

        # Reset the percentage label
        match_percentage_label.config(
            text="Match: —"
        )


# Open the selected vacancy for viewing or editing
def open_selected_vacancy(event=None):
    if event is not None:
        row = vacancies_table.identify_row(event.y)
        if not row:
            return
        vacancies_table.selection_set(row)
    selected = vacancies_table.selection()
    if not selected:
        messagebox.showwarning("No Selection", "Please select a vacancy to view or edit.")
        return
    for vacancy in get_vacancies():
        if str(vacancy[0]) == selected[0]:
            open_add_vacancy(vacancy)
            return


vacancies_table.bind("<Double-1>", open_selected_vacancy)

vacancy_actions = ttk.Frame(vacancies_tab)


# Create a button to delete a selected vacancy
delete_button = ttk.Button(
    vacancy_actions,
    text="✕ Delete Vacancy",
    command=remove_selected_vacancy,
    style="Danger.TButton"
)

delete_button.pack(side="right")

edit_button = ttk.Button(vacancy_actions, text="View / Edit Vacancy",
                         command=open_selected_vacancy, style="Primary.TButton")
edit_button.pack(side="right", padx=(0, 10))


# Create a section for the skill matching results
skill_match_frame = ttk.LabelFrame(
    vacancies_tab,
    text="Skill Match Analysis",
    padding=15
)

# Position the section below the vacancies table
skill_match_frame.pack(
    side="bottom",
    fill="x",
    padx=20,
    pady=(0, 20)
)
vacancy_actions.pack(side="bottom", fill="x", padx=20, pady=(0, 10))
vacancies_table.pack(fill="both", expand=True, padx=20, pady=(0, 20))


# Display required, matching, and missing skills
skills_label = ttk.Label(
    skill_match_frame,
    text="Select a vacancy to view its skill match.",
    wraplength=1000,
    justify="left"
)

# Position the results inside the section
skills_label.pack(anchor="w")


# Progress bar for the skill match percentage
match_progress = ttk.Progressbar(
    skill_match_frame,
    orient="horizontal",
    length=400,
    mode="determinate",
    maximum=100,
    style="Match.Horizontal.TProgressbar"
)

match_progress.pack(
    fill="x",
    pady=(15, 5)
)


# Display the percentage below the progress bar
match_percentage_label = ttk.Label(
    skill_match_frame,
    text="Match: —",
    font=("Segoe UI", 10, "bold"),
    foreground=NAVY
)

match_percentage_label.pack(anchor="w")


# Display skill matching results for the selected vacancy
def show_vacancy_skills(event):
    selected = vacancies_table.selection()

    # Stop if no vacancy is selected
    if not selected:
        return

    vacancy_id = selected[0]
    vacancies = get_vacancies()

    # Find the selected vacancy
    for vacancy in vacancies:
        if str(vacancy[0]) == vacancy_id:
            description = vacancy[3]

            # Retrieve custom recognized skills from the database
            custom_skills = [
                skill[1] for skill in get_custom_skills()
            ]

            # Detect predefined and custom skills
            required_skills = detect_skills(
                description,
                custom_skills
            )

            # Retrieve the user's saved skills
            saved_skills = get_my_skills()
            my_skills = [skill[1] for skill in saved_skills]

           
            # Compare required skills with the user's skills
            matching, missing, percentage = compare_skills(
                required_skills, my_skills
            )

            # Prepare the results for display
            if required_skills:
                results = (
                    "Required Skills: " + ", ".join(required_skills) +
                    "\nMatching Skills: " + (", ".join(matching) or "None") +
                    "\nMissing Skills: " + (", ".join(missing) or "None") +
                    f"\nMatch Percentage: {percentage:.1f}%"
                )
            else:
                results = "No recognized skills found in this vacancy."

            # Update the skill analysis results
            skills_label.config(text=results)

            # Update the visual match percentage
            if required_skills:
                match_progress["value"] = percentage
                match_percentage_label.config(
                    text=f"Match: {percentage:.1f}%"
                )
            else:
                match_progress["value"] = 0
                match_percentage_label.config(
                    text="Match: N/A"
                )

            break

# Run the function whenever the table selection changes
vacancies_table.bind("<<TreeviewSelect>>", show_vacancy_skills)


def refresh_selected_vacancy():
    if vacancies_table.selection():
        show_vacancy_skills(None)


# Create a heading for the My Profile tab
skills_heading = ttk.Label(
    skills_tab,
    text="My Personal Skills",
    font=("Arial", 16, "bold")
)
skills_heading.pack(pady=(20, 5))

# Explain what personal skills are used for
skills_description = ttk.Label(
    skills_tab,
    text="Select the skills you have. These are used to calculate your match with job vacancies.",
    wraplength=700
)
skills_description.pack(pady=(0, 15))


# Get all skills available for selection
def get_available_skills():
    available_skills = set(all_recognized_skills)

    # Include custom recognized skills from the database
    for custom_skill in get_custom_skills():
        available_skills.add(custom_skill[1])

    return sorted(available_skills)


# Label for selecting a personal skill
skill_entry_label = ttk.Label(
    skills_tab,
    text="Select a skill to add"
)
skill_entry_label.pack(pady=(5, 0))


# Create a searchable dropdown for personal skills
skill_entry = ttk.Combobox(
    skills_tab,
    width=40,
    values=get_available_skills()
)

# Center the skill selector
skill_entry.pack(
    anchor="center",
    pady=(10, 15)
)



# Filter the available skills while typing
def filter_personal_skills(event):
    search_text = skill_entry.get().strip().lower()

    matching_skills = [
        skill for skill in get_available_skills()
        if search_text in skill.lower()
        or any(
            search_text in alias.lower()
            for alias in SKILL_ALIASES.get(skill, [])
        )
    ]

    skill_entry["values"] = matching_skills

# Update suggestions when the user types
skill_entry.bind("<KeyRelease>", filter_personal_skills)


# Save the skill entered by the user
def save_skill():
    skill_name = skill_entry.get().strip()

    # Check whether the user entered a skill
    if not skill_name:
        messagebox.showwarning(
            "Missing Skill",
            "Please enter a skill."
        )
        return

    # Get all recognized skills
    recognized_skills = {
        skill.lower(): skill
        for skill in all_recognized_skills
    }

    # Include custom recognized skills
    for custom_skill in get_custom_skills():
        recognized_skills[custom_skill[1].lower()] = custom_skill[1]

    # Check whether the skill is already in the user's profile
    existing_skills = get_my_skills()

    for skill in existing_skills:
        if skill[1].lower() == skill_name.lower():
            messagebox.showwarning(
                "Duplicate Skill",
                "This skill already exists in your profile."
            )
            return

    # Ask whether an unrecognized skill should be added
    if skill_name.lower() not in recognized_skills:
        confirm = messagebox.askyesno(
            "Skill Not Recognized",
            f"'{skill_name}' is not currently recognized.\n\n"
            "Would you like to add it to skill recognition "
            "and your personal profile?"
        )

        if not confirm:
            return

        # Save the new skill to the recognition system
        add_custom_skill(skill_name)

        # Update the custom skills list
        load_custom_skills()

        # Update the available skills in the dropdown
        skill_entry["values"] = get_available_skills()

        # Refresh the skill frequency analysis
        load_skill_frequencies()
        display_skill_chart()

    else:
        # Use the standard spelling of an existing skill
        skill_name = recognized_skills[skill_name.lower()]

    # Check again using the standard skill name
    for skill in existing_skills:
        if skill[1].lower() == skill_name.lower():
            messagebox.showwarning(
                "Duplicate Skill",
                "This skill already exists in your profile."
            )
            return

    # Save the skill to the personal profile
    add_skill(skill_name)

    # Clear the input field
    skill_entry.delete(0, tk.END)

    # Refresh the personal skills table
    load_my_skills()

    # Update the selected vacancy's skill match
    refresh_selected_vacancy()

    messagebox.showinfo(
        "Success",
        "Skill added successfully!"
    )


# Create a button for adding skills
add_skill_button = ttk.Button(
    skills_tab,
    text="＋ Add Skill",
    command=save_skill,
    style="Primary.TButton"
)

# Position the Add Skill button
add_skill_button.pack(
    anchor="e",
    padx=40,
    pady=(0, 20)
)


# Create a table to display the user's saved skills
skills_table = ttk.Treeview(
    skills_tab,
    columns=("Skill Name",),
    show="headings",
    height=6,
    style="Skills.Treeview"
)

# Set the heading for the skills column
skills_table.heading("Skill Name", text="My Skills")

# Display the table without stretching it
skills_table.pack(
    fill="x",
    padx=40,
    pady=(20, 15)
)


# Configure alternating row colors
skills_table.tag_configure("even", background="#FFFFFF")
skills_table.tag_configure("odd", background="#EDF3F9")



# Load saved skills from the database into the table
def load_my_skills():
    # Clear the existing rows
    for item in skills_table.get_children():
        skills_table.delete(item)

    # Retrieve the user's saved skills
    skills = get_my_skills()

    # Insert each skill into the table
    for index, skill in enumerate(skills):
        row_color = "even" if index % 2 == 0 else "odd"

        skills_table.insert(
            "",
            "end",
            iid=str(skill[0]),
            values=(skill[1],),
            tags=(row_color,)
        )


# Display saved skills when the application starts
load_my_skills()


# Delete the selected skill from the database
def remove_selected_skill():
    selected = skills_table.selection()

    # Check whether a skill was selected
    if not selected:
        messagebox.showwarning("No Selection", "Please select a skill to delete.")
        return

    # Get the database ID of the selected skill
    skill_id = selected[0]

    # Ask the user to confirm the deletion
    confirm = messagebox.askyesno(
        "Delete Skill",
        "Are you sure you want to delete this skill?"
    )

    if confirm:
        # Delete the skill from SQLite
        delete_skill(skill_id)

        # Refresh the table
        load_my_skills()

        # Update the selected vacancy's skill match
        refresh_selected_vacancy()


# Button to delete the selected skill
delete_skill_button = ttk.Button(
    skills_tab,
    text="✕ Delete Skill",
    command=remove_selected_skill,
    style="Danger.TButton"
)

# Position the Delete Skill button
delete_skill_button.pack(
    anchor="e",
    padx=40,
    pady=(0, 20)
)


# Position the Manage Skill Recognition button
manage_skills_button.pack(
    anchor="e",
    padx=40,
    pady=(0, 20)
)


load_vacancies()
# Keep the window open until the user closes it
root.mainloop()
