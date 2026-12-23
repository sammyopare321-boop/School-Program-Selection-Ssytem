# School and Programme Selection System

## 📌 Project Overview

The **School and Programme Selection System** is a simple Python command-line application that allows users to select a Senior High School (SHS), choose an academic programme offered by the selected institution, and view the corresponding core and elective subjects.

The application demonstrates the practical use of Python functions, conditional statements, loops, user input, and string formatting to develop a basic school selection system.

## 🚀 Features

- **School Selection:** Users can choose from three available Senior High Schools:
  - Pope John SHS
  - Ghanass SHS
  - New Juaben SHS

- **Programme Selection:** Displays the academic programmes available at the selected school:
  - General Science
  - General Arts
  - Home Economics

- **Core Subject Display:** Automatically displays the four core subjects associated with the selected programme.

- **Elective Subject Display:** Displays elective subjects based on the selected academic programme.

- **School-Programme Validation:** Checks whether a particular programme is offered by the selected school.

- **Input Validation:** Identifies invalid school and programme selections.

## 🏫 Available Schools and Programmes

| Senior High School | Available Programmes |
|---|---|
| Pope John SHS | General Science, General Arts, Home Economics |
| Ghanass SHS | General Science, General Arts |
| New Juaben SHS | General Arts, Home Economics |

## 📚 Subject Structure

### Core Subjects

The following core subjects are displayed across all available programmes:

1. English
2. Social Studies
3. Core Mathematics
4. Integrated Science

### Elective Subjects

**General Science**
- Chemistry
- Physics
- Biology

**General Arts**
- History
- Government
- Elective Mathematics

**Home Economics**
- Chemistry
- Physics
- Biology

## 🛠️ Technologies Used

- **Python 3:** Core programming language.
- **Python Functions:** Used to organize reusable operations for displaying core and elective subjects.
- **Conditional Statements:** Used to control school and programme selection logic.
- **For Loops:** Used to iterate through and display subject lists.
- **User Input:** Used to receive school and programme selections.
- **String Formatting:** Used to generate dynamic messages based on user selections.

## ⚙️ Installation and Execution

### Prerequisites

Ensure that Python 3 is installed on your computer.

You can verify your Python installation by running:

```bash
python --version
```

### Clone the Repository

```bash
git clone <repository-url>
```

Navigate into the project directory:

```bash
cd <project-directory>
```

### Run the Program

Execute the Python file using:

```bash
python school_selection.py
```

Replace `school_selection.py` with the actual name of your Python file if different.

## 💻 How the Program Works

1. The application prompts the user to select one of the three available Senior High Schools.
2. Based on the selected school, the application displays the programmes offered by that institution.
3. The user selects an academic programme.
4. The application calls the appropriate functions to display the core and elective subjects.
5. If the selected programme is unavailable at the chosen school, the application displays an appropriate validation message.

## 🧠 Programming Concepts Demonstrated

This project demonstrates the following fundamental Python programming concepts:

- Function definition and function calls.
- Code reusability through user-defined functions.
- Conditional logic using `if`, `elif`, and `else`.
- Iteration using `for` loops.
- Lists and list traversal.
- User interaction using the `input()` function.
- Dynamic output using f-strings.
- Basic input validation.

## 🔮 Future Improvements

Potential enhancements include:

- Implementing case-insensitive input validation.
- Introducing a graphical user interface (GUI).
- Adding more Senior High Schools and academic programmes.
- Implementing a student registration module.
- Generating a school and programme selection receipt.
- Integrating a database to store student selections.

## 👨‍💻 Author

**Samuel Opare**

Python Programming | Computer Science

---

*This project was developed as a practical demonstration of Python functions, conditional statements, loops, and basic application logic.*