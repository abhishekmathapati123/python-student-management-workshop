<div align="center">

<!-- Header Banner -->
<img src="./assets/banner.svg" width="100%" alt="Python Workshop Banner" />

<!-- Badges -->
<p>
  <img src="https://img.shields.io/badge/Python-3.13%2B-3776AB?style=for-the-badge&logo=python&logoColor=FFD43B" alt="Python 3.13+" />
  <img src="https://img.shields.io/badge/Requests-HTTP%20API-FF6F00?style=for-the-badge&logo=python&logoColor=white" alt="Requests" />
  <img src="https://img.shields.io/badge/Unittest-Testing-2EA44F?style=for-the-badge&logo=checkmarx&logoColor=white" alt="Unittest" />
  <a href="https://github.com/abhishekmathapati123/python-student-management-workshop/actions/workflows/tests.yml">
    <img src="https://github.com/abhishekmathapati123/python-student-management-workshop/actions/workflows/tests.yml/badge.svg" alt="Python Unit Tests" />
  </a>
  <img src="https://img.shields.io/badge/Codespaces-Ready-8957E5?style=for-the-badge&logo=github&logoColor=white" alt="GitHub Codespaces Ready" />
</p>

<p>
  <strong>A hands-on, two-day Python learning repository covering core Python fundamentals, modular design, file & JSON persistence, REST API integration, and unit testing — built around a CLI Student Management System.</strong>
</p>

[Overview](#-overview) • [Project Structure](#-project-structure) • [Curriculum](#-workshop-curriculum) • [How to Run](#-how-to-run) • [Codespaces](#-github-codespaces)

</div>

---

## ✨ Overview

This repository contains exercises and a progressive **Student Management System** application organized across two workshop days:

- 🟨 **Day 1 — Core Python & CLI Application:** Functions, modules, file handling, exception handling, OOP (`Student`, `StudentManager`), and JSON persistence (`students.json`).
- 🟦 **Day 2 — APIs, Integration & Unit Testing:** Making HTTP requests with `requests`, extending the Student Management System with external API data, and writing automated tests with `unittest`.

---

## 📂 Project Structure

```text
python-student-management-workshop/
├── .devcontainer/
│   └── devcontainer.json          # GitHub Codespaces (Python 3.13 + requests)
├── .github/
│   └── workflows/
│       └── tests.yml              # GitHub Actions CI for automated unit tests
├── assets/
│   ├── banner.svg                 # Custom SVG header banner
│   └── footer.svg                 # Custom SVG footer banner
├── day1/
│   ├── application/               # Complete CLI Student Management System
│   │   ├── main.py                # Interactive menu & app entry point
│   │   ├── student.py             # Student model & grade/percentage logic
│   │   ├── student_manager.py     # CRUD operations on Student records
│   │   └── storage.py             # JSON load/save helpers
│   ├── exceptions/
│   │   └── main.py                # Exception handling practice
│   ├── file_handling/
│   │   └── main.py                # File read/write practice
│   ├── functions/
│   │   └── student_functions.py   # Functions & calculations
│   └── modules/
│       ├── result_calculator.py   # Custom module for result calculation
│       └── student_modules.py     # Importing and using custom modules
├── day2/
│   ├── api/
│   │   └── basic_api_request.py   # Intro GET request using requests
│   ├── application/               # Enhanced Student Management System
│   │   ├── __init__.py
│   │   ├── main.py                # Full CRUD + validation + Class Statistics
│   │   ├── student.py             # Student class & grade calculation
│   │   ├── student_api.py         # External REST API integration (requests)
│   │   ├── student_manager.py     # StudentManager class
│   │   └── storage.py             # JSON storage helpers
│   └── testing/
│       └── test_student.py        # Full unittest suite (OOP, JSON, mocked API)
├── requirements.txt               # Project dependencies
├── .gitignore
└── README.md
```

---

## 🗓️ Workshop Curriculum

<table>
  <thead>
    <tr>
      <th>Day</th>
      <th>Topic</th>
      <th>Folder / File</th>
      <th>What You'll Practice</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Day 1</strong></td>
      <td>🔧 Functions</td>
      <td><code>day1/functions/student_functions.py</code></td>
      <td>Defining functions, parameters, return values</td>
    </tr>
    <tr>
      <td><strong>Day 1</strong></td>
      <td>📦 Modules</td>
      <td><code>day1/modules/</code></td>
      <td>Splitting logic across Python modules & imports</td>
    </tr>
    <tr>
      <td><strong>Day 1</strong></td>
      <td>📄 File Handling</td>
      <td><code>day1/file_handling/main.py</code></td>
      <td>Reading and writing text files safely</td>
    </tr>
    <tr>
      <td><strong>Day 1</strong></td>
      <td>🛡️ Exceptions</td>
      <td><code>day1/exceptions/main.py</code></td>
      <td>Handling runtime errors with <code>try/except</code></td>
    </tr>
    <tr>
      <td><strong>Day 1</strong></td>
      <td>🎓 CLI App</td>
      <td><code>day1/application/main.py</code></td>
      <td>Full CRUD Student Management System with JSON storage</td>
    </tr>
    <tr>
      <td><strong>Day 2</strong></td>
      <td>🌐 REST APIs</td>
      <td><code>day2/api/basic_api_request.py</code></td>
      <td>HTTP <code>GET</code> requests, status checks, JSON parsing</td>
    </tr>
    <tr>
      <td><strong>Day 2</strong></td>
      <td>🔗 API App</td>
      <td><code>day2/application/</code></td>
      <td>Extending the Student app with external API lookups</td>
    </tr>
    <tr>
      <td><strong>Day 2</strong></td>
      <td>🧪 Unit Testing</td>
      <td><code>day2/testing/test_student.py</code></td>
      <td>Writing and running test cases with <code>unittest</code></td>
    </tr>
  </tbody>
</table>

---

## 🚀 How to Run

### 1️⃣ Prerequisites

- **Python 3.10+** (tested with Python 3.13 / 3.15)
- **pip** (comes with Python)

Check your Python version:

```bash
python --version
```

### 2️⃣ Install Dependencies

Install the required packages from `requirements.txt`:

```bash
pip install -r requirements.txt
```

### 3️⃣ Run the Day 1 Student Management System

Navigate into `day1/application` so local module imports resolve cleanly, then run `main.py`:

```bash
cd day1/application
python main.py
```

You'll see the interactive menu:

```text
===== Student Management System =====
1. Add Student
2. View Students
3. Find Student
4. Update Student
5. Delete Student
6. Exit
```

> 💡 Student records are saved automatically to `students.json` inside `day1/application/`.

### 4️⃣ Run Other Day 1 Exercises

```bash
python day1/functions/student_functions.py
python day1/exceptions/main.py
python day1/file_handling/main.py

cd day1/modules
python student_modules.py
```

### 5️⃣ Run Day 2 API & App Exercises

```bash
# Basic API request example (requires internet + requests)
python day2/api/basic_api_request.py

# Day 2 Student Management System (with API lookup, input validation & Class Statistics)
cd day2/application
python main.py
```

### 6️⃣ Run Unit Tests

Run the full `unittest` suite from the repository root:

```bash
python -m unittest discover -s day2/testing -v
```

### 📸 Sample Output

```text
===== Student Management System =====
1. Add Student
2. View Students
3. Find Student
4. Update Student
5. Delete Student
6. Class Statistics
7. Exit
Enter your choice: 6

--- Class Statistics ---
Total Students : 3
Class Average  : 84.33%
Top Performer  : Anil (91.67%)
```

---

## ☁️ GitHub Codespaces

Prefer zero local setup? Open this repository directly in **GitHub Codespaces**!

1. Click the green **`<> Code`** button on GitHub.
2. Switch to the **Codespaces** tab.
3. Click **Create codespace on main**.
4. Wait for the devcontainer (`.devcontainer/devcontainer.json`) to finish building — Python 3.13 and `requests` are pre-installed automatically!

---

## 🛠️ Tech Stack

<p>
  <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/JSON-000000?style=flat-square&logo=json&logoColor=white" alt="JSON" />
  <img src="https://img.shields.io/badge/Requests-2CA5E0?style=flat-square&logo=python&logoColor=white" alt="Requests" />
  <img src="https://img.shields.io/badge/VS%20Code-007ACC?style=flat-square&logo=visual-studio-code&logoColor=white" alt="VS Code" />
  <img src="https://img.shields.io/badge/GitHub%20Codespaces-181717?style=flat-square&logo=github&logoColor=white" alt="GitHub Codespaces" />
</p>

---

<div align="center">
  <img src="./assets/footer.svg" width="100%" alt="Python Workshop Footer" />
</div>
