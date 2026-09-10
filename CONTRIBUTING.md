# Contributing to Course Management System

Thank you for taking the time to contribute! 🎉  
Please read these guidelines before opening an issue or pull request.

---

## Table of Contents

- [Code of Conduct](#code-of-conduct)
- [Getting Started](#getting-started)
- [Branching Strategy](#branching-strategy)
- [Commit Message Format](#commit-message-format)
- [Running Tests](#running-tests)
- [Pull Request Checklist](#pull-request-checklist)
- [Reporting Bugs](#reporting-bugs)
- [Suggesting Features](#suggesting-features)

---

## Code of Conduct

Be kind, respectful, and constructive. All contributors are expected to follow the
[Contributor Covenant](https://www.contributor-covenant.org/version/2/1/code_of_conduct/).

---

## Getting Started

1. **Fork** the repository and clone your fork:

   ```bash
   git clone https://github.com/<your-username>/Course-management-system.git
   cd Course-management-system
   ```

2. **Create a virtual environment** and install dependencies:

   ```bash
   python -m venv venv
   source venv/bin/activate          # Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. **Apply migrations** and (optionally) seed sample data:

   ```bash
   python manage.py migrate
   python manage.py seed_courses     # optional
   ```

4. **Run the dev server**:

   ```bash
   python manage.py runserver
   ```

---

## Branching Strategy

| Branch type | Naming pattern | Example |
|---|---|---|
| Feature | `feat/<short-description>` | `feat/course-ratings` |
| Bug fix | `fix/<short-description>` | `fix/csv-encoding` |
| Documentation | `docs/<short-description>` | `docs/api-guide` |
| Refactor | `refactor/<short-description>` | `refactor/views-cleanup` |

Always branch off **`main`**:

```bash
git checkout main
git pull origin main
git checkout -b feat/my-new-feature
```

---

## Commit Message Format

Follow the [Conventional Commits](https://www.conventionalcommits.org/) spec:

```
<type>(<optional scope>): <short summary>

[optional body]

[optional footer]
```

**Types:** `feat`, `fix`, `docs`, `style`, `refactor`, `test`, `chore`

**Examples:**

```
feat(courses): add instructor rating field to Course model
fix(export): handle empty queryset in CSV export view
test(views): add tests for CourseExportCsvView filter params
docs: update README setup instructions for PostgreSQL
```

---

## Running Tests

Run the full test suite before submitting a PR:

```bash
python manage.py test courses
```

To run a specific test class or method:

```bash
python manage.py test courses.tests.CourseModelTest
python manage.py test courses.tests.CourseModelTest.test_str_returns_title
```

For verbose output:

```bash
python manage.py test courses --verbosity=2
```

> **All tests must pass** before a PR will be reviewed.

---

## Pull Request Checklist

Before opening a pull request, make sure:

- [ ] Your branch is up to date with `main`
- [ ] All existing tests pass (`python manage.py test courses`)
- [ ] You have written tests for any new functionality
- [ ] Your code follows PEP 8 style (use `flake8` or `ruff` to check)
- [ ] Django's system check passes (`python manage.py check`)
- [ ] The `README.md` is updated if you added a new feature or changed setup steps
- [ ] Your commit messages follow the Conventional Commits format

---

## Reporting Bugs

Open a [GitHub Issue](https://github.com/guruprasath-s-b/Course-management-system/issues) and include:

- A clear title and description
- Steps to reproduce the problem
- Expected vs. actual behaviour
- Django version and Python version (`python manage.py version`)
- Any relevant error messages or stack traces

---

## Suggesting Features

Open a [GitHub Issue](https://github.com/guruprasath-s-b/Course-management-system/issues) with the label **`enhancement`** and describe:

- The problem you are trying to solve
- Your proposed solution
- Any alternatives you considered

---

Thank you for helping improve this project! 🚀
