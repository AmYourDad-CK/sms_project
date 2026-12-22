## Project Overview
A Django-based Student Management System for managing departments, students, courses, and enrollments through Django Admin.

## Technologies Used
- Python
- Django 5.2
- SQLite3
- Django Jazzmin
- Pillow
- Git and GitHub

## Project Structure
- `config/` – Project settings and main URLs.
- `departments/` – Department application.
- `students/` – Student application.
- `courses/` – Course and Enrollment applications.
- `manage.py` – Django project management.
- `requirements.txt` – Project dependencies.
- `README.md` – Project documentation.

## Database Models
1. **Department:** Stores department information.
2. **Student:** Stores student details and profile images.
3. **Course:** Stores course information and credit hours.
4. **Enrollment:** Connects students with courses.

### Relationships
- One department has multiple students.
- One department has multiple courses.
- Students and courses have a many-to-many relationship through Enrollment.
- ForeignKey relationships use `PROTECT` and `CASCADE`.
- Unique constraints prevent duplicate enrollments.

## Installation and Setup

```bash
# Create virtual environment
py -m venv venv

# Activate environment (Windows)
venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt

# Apply migrations
python manage.py migrate

# Create admin user
python manage.py createsuperuser

# Run server
python manage.py runserver
```
 admin panel  http://127.0.0.1:8000/ 

## Development Steps
1. Create Django project.
2. Create virtual environment.
3. Install required packages.
4. Create three Django applications.
5. Register applications in settings.py.
6. Create database models.
7. Configure model relationships.
8. Create and apply migrations.
9. Register models in Django Admin.
10. Customize admin using Jazzmin.
11. Add initial data.
12. Test models and relationships.
13. Upload project to GitHub.

## Initial Data Requirements

| Model | Minimum Records |
|---|---:|
| Departments | 4 |
| Students | 20 |
| Courses | 8 |
| Enrollments | 25 |

## Testing
- Check database records.
- Test model relationships.
- Test duplicate enrollment prevention.
- Test department deletion protection.
- Verify Django Admin and Jazzmin.

```bash
python manage.py check
python manage.py makemigrations
python manage.py migrate
```

## GitHub Submission

```bash
git init
git add .
git commit -m "Initial Django project"
git branch -M main
git remote add origin YOUR_GITHUB_URL
git push -u origin main

git tag -a week-1 -m "Week 1 submission"
git push origin main --tags
```

## Conclusion
This project demonstrates Django project initialization, multiple applications, database models, relationships, migrations, Django Admin customization, Jazzmin integration, and GitHub version control.
