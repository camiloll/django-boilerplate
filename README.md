# Django Boilerplate

## 1. Project Overview

This project is a **minimal task + project management web app** built with **Django**.

You can:

- Sign up / log in / log out.
- Create projects.
- Create tasks (optionally assigned to a project).
- Mark tasks complete.

The goal is to stay **small, readable, and easy to experiment with** so you can focus on learning how a Django app is put together: URLs, views, templates, models, forms, authentication, and CSRF.

---

## 2. Learning Goals

By working with this repo you will:

- Understand a basic **Django project structure**.
- Read and write **URL patterns** and **view functions / class-based views**.
- Use **templates** (inheritance, blocks) and Django template tags (`{% url %}`, `{% csrf_token %}`).
- Work with a database via **Django models** (`Task`, `Project`).
- Handle **forms**, **POST requests**, **messages**, and **CSRF protection**.
- Use **authentication** (signup/login/logout) and protect views with login checks.
- Read and implement **TODO / CHALLENGE** comments in the code.

---

## 3. Tech Stack

- **Python 3.14+**
- **Django 6.0**
- **SQLite** (default dev database)
- **python-dotenv** (loads environment variables from `.env`)

---

## 4. Project Structure

High-level layout:

```text
.
├── README.md
├── requirements.txt
├── pyproject.toml
└── tasker/
    ├── manage.py
    ├── tasker/
    │   ├── settings.py
    │   ├── urls.py
    │   ├── wsgi.py
    │   └── asgi.py
    ├── tasks/
    │   ├── models.py
    │   ├── forms.py
    │   ├── views.py
    │   └── urls.py
    ├── projects/
    │   ├── models.py
    │   ├── forms.py
    │   ├── views.py
    │   └── urls.py
    ├── accounts/
    │   ├── views.py
    │   ├── urls.py
    │   └── forms.py
    └── templates/
        ├── base.html
        ├── registration/
        │   └── login.html
        ├── accounts/
        │   └── signup.html
        ├── projects/
        │   ├── project_form.html
        │   └── project_list.html
        └── tasks/
            ├── task_form.html
            └── task_list.html
```

Key pieces:

- **Project URLs**: [tasker/tasker/urls.py](tasker/tasker/urls.py)
  - Routes `/accounts/`, `/projects/`, and the tasks app at `/`.
- **Tasks app**: [tasker/tasks/views.py](tasker/tasks/views.py)
  - Task list (class-based view), create task, complete task.
- **Templates**: [tasker/templates/base.html](tasker/templates/base.html)
  - Shared layout + auth nav; other pages extend it.

---

## 5. Getting Started

### Prerequisites

- **Python 3.14+**
- `pip` (or `uv`)

### 5.1. Install dependencies

Using `pip`:

```bash
pip install -r requirements.txt
```

Using `uv`:

```bash
uv sync
```

### 5.2. Create a `.env` file

Create a `.env` file in the repo root (same folder as this README):

```bash
cat > .env << 'EOF'
DJANGO_SECRET_KEY=change-me-in-production
EOF
```

Notes:

- `DJANGO_SECRET_KEY` is required by Django. In production, use a strong random value.

---

## 6. Running the App

### 6.1. Change to the app directory

```bash
cd tasker
```

### 6.2. Run migrations

```bash
python manage.py migrate
```

### 6.3. Start the dev server

```bash
python manage.py runserver
```

Open:

- `http://127.0.0.1:8000/`

Stop the server with Ctrl+C.

---

## 7. Using the App

### Main UI (Tasks)

- **`GET /`** – List your tasks
- **`GET|POST /new/`** – Create a task
- **`POST /<id>/complete/`** – Mark a task complete

Tasks are **user-owned**: task queries filter by `owner=request.user`.

### Projects

- **`GET /projects/`** – List your projects
- **`GET|POST /projects/new/`** – Create a project (exact routes depend on `projects/urls.py`)

### Accounts & authentication

- **`/accounts/`** includes a custom signup view.
- Django’s built-in auth routes are included (login/logout/password management).

### CSRF protection

Any HTML form that makes a `POST` must include:

```django
{% csrf_token %}
```

You can see this in templates like:

- [tasker/templates/tasks/task_list.html](tasker/templates/tasks/task_list.html)
- [tasker/templates/base.html](tasker/templates/base.html)

---

## 8. Code Tour

### 8.1. The `Task` model

See [tasker/tasks/models.py](tasker/tasks/models.py).

Conceptually:

- `title: CharField`
- `completed: BooleanField`
- `created_at: DateTimeField(auto_now_add=True)`
- `owner: ForeignKey(User)`
- `project: ForeignKey(Project, nullable)`

### 8.2. Views and query filtering

See [tasker/tasks/views.py](tasker/tasks/views.py).

- `TaskListView.get_queryset()` filters tasks to the logged-in user.
- `create_task` saves a new task with `owner=request.user`.
- `complete_task` is POST-only and updates a single task.

### 8.3. Templates

- [tasker/templates/base.html](tasker/templates/base.html) defines the layout and nav.
- Tasks pages extend it:
  - [tasker/templates/tasks/task_list.html](tasker/templates/tasks/task_list.html)
  - [tasker/templates/tasks/task_form.html](tasker/templates/tasks/task_form.html)

---

## 9. Extending the Project (Challenges)

Look for `CHALLENGE` / `TODO` markers in the code.

### 9.1. Tasks: uncomplete / delete and bulk actions

Add routes (and buttons in the UI) to:

- **Delete task**.
- **Mark task as uncompleted**.
- **Toggle all tasks** complete/incomplete.
- **Delete all tasks**.
- **Delete only completed tasks**.

Where to add the pieces:

- Views: add the new POST handlers in [tasker/tasks/views.py](tasker/tasks/views.py)
- URLs: wire routes in [tasker/tasks/urls.py](tasker/tasks/urls.py)
- UI: add forms/buttons in [tasker/templates/tasks/task_list.html](tasker/templates/tasks/task_list.html)

### 9.2. Projects: archive / delete actions

Add routes (and buttons in the UI) to:

- **Archive a project** (soft-hide it from the project list).
- **Unarchive a project**.
- **Delete a project**.

Where to add the pieces (markers are already placed):

- Views: add the new POST handlers in [tasker/projects/views.py](tasker/projects/views.py)
- URLs: wire routes in [tasker/projects/urls.py](tasker/projects/urls.py)
- UI: add forms/buttons in [tasker/templates/projects/project_list.html](tasker/templates/projects/project_list.html)

---

## 10. Troubleshooting / FAQ

**Q: I get `The SECRET_KEY setting must not be empty.`**

- Ensure `.env` exists and contains `DJANGO_SECRET_KEY=...`.
- Restart the dev server after changing `.env`.

**Q: I get database errors or missing tables.**

- Run `python manage.py makemigrations tasks projects`.
- Run `python manage.py migrate`.

**Q: I can't access Django admin panel.**

- Run `python manage.py createsuperuser`.
- Go to `/admin/` in the browser.

**Q: POST actions fail with CSRF errors.**

- Ensure templates include `{% csrf_token %}` inside the `<form>`.
- Ensure you’re using POST (not GET) for state-changing actions.

---

## 11. Next Steps

Once you’re comfortable with this app, you can:

- Add edit for individual tasks.
- Add task priorities / due dates.
- Add tags as a separate model for tasks.
- Add view for each project's tasks list.
- Add edit project details (name, tasks within project and order).
- Add pagination or filters to the task list.
- Add tests for views, forms, and models.
- Switch from SQLite to Postgres for a more production-like setup.
