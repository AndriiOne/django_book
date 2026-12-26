# Django for Beginners: my projects

Code I wrote while working through *Django for Beginners* (5th edition) by William S. Vincent.
Each project has its own folder in `code/`.

**Live site:** https://andrii-dev-notes.onrender.com
It is the final project of the book, with my notes on every chapter.
The site runs on a free plan, so the first load can take up to a minute.

## Projects

| Folder | Chapters | What it covers |
| --- | --- | --- |
| `ch1-setup` | 1 | Virtual environment, first Django project |
| `helloworld` | 2 | Views, URLs, apps |
| `personal_website` | 3 | Function-based views, templates, context |
| `company` | 4 | `TemplateView`, template inheritance, tests |
| `message-board` | 5 | Models, migrations, admin, `ListView` |
| `blog` | 6–8 | CRUD with generic views, forms, static files, login and sign up |
| `news` | 9–16 | Custom user model, permissions, comments, deployment |

## Main project: `news`

A newspaper site where users publish articles and comment on them.

- Custom user model with an `age` field
- Sign up, login, password change and password reset (emails are printed to the console)
- Articles are public; creating one requires login
- Only the author or a superuser can edit or delete an article
- Comments for logged-in users

What I added beyond the book:

- English / Ukrainian switch, including article texts and dates
- Own page design
- Deployment on Render with a Neon PostgreSQL database instead of Heroku

**Stack:** Python, Django 5.0, PostgreSQL, Bootstrap 5, django-crispy-forms, WhiteNoise, Gunicorn, Render, Neon

## Run `news` locally

Requires Python 3.10 or newer.

```bash
git clone https://github.com/AndriiOne/django_book.git
cd django_book/code/news
python -m venv .venv
```

Activate the virtual environment:

```bash
source .venv/bin/activate      # macOS / Linux
.venv\Scripts\activate         # Windows
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file in `code/news`:

```env
SECRET_KEY=your-secret-key
DEBUG=True
```

| Variable | Required | Default |
| --- | --- | --- |
| `SECRET_KEY` | yes | none |
| `DEBUG` | no | `False` |
| `DATABASE_URL` | no | `sqlite:///db.sqlite3` |
| `ALLOWED_HOSTS` | no | `.onrender.com,localhost,127.0.0.1` |

Create the database and start the server:

```bash
python manage.py migrate
python manage.py createsuperuser --username admin
python manage.py loaddata initial_data
python manage.py runserver
```

The username must be `admin`, because the sample articles belong to that user.
Open http://127.0.0.1:8000/.

## Run the other projects

They use SQLite and need only Django:

```bash
cd code/blog
pip install "Django==5.0.14"
python manage.py migrate
python manage.py runserver
```

## Tests

Run this in a project folder:

```bash
python manage.py test
```

For `news`, collect the static files first:

```bash
python manage.py collectstatic --noinput
```
