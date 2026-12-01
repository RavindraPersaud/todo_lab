# Todo Application Lab

A Django Todo application built for CSE3101 (Internet Computing II).

**Author:** Ravindra Persaud
**Branch:** The latest code is on `new_branch` (default branch).

## Features
- Sign up and sign in to manage your own tasks
- Add, view, edit and delete tasks

## Setup
1. Clone the repository
2. (Optional) Create and activate a virtual environment
3. Install dependencies: `pip install -r requirements.txt`
4. Apply migrations: `python manage.py migrate`. The ownership migration permanently deletes existing tasks and preserves user accounts.
5. Start the server: `python manage.py runserver`
6. Open http://127.0.0.1:8000/ in your browser and sign up or sign in
