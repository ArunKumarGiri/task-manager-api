Task Manager API – Django + JWT

Hi
This project is a simple Task Manager API built using Django and Django REST Framework.
In this project, user can register, login using JWT token and then create, update, delete their own tasks.
Only logged in user can manage tasks. Without login, API will not allow access.

----------------What This Project Does----------------

User Registration:-
User Login (JWT Token based)
Create Task
View All Tasks (only your own)
Update Task
Delete Task
Pagination added
Filter tasks by completed true/false
Swagger documentation added
Unit tests added

 -------------------Technology Used 

Python
Django
Django REST Framework
Simple JWT
drf-yasg (for Swagger docs)
SQLite database (default)

 ----------------How To Setup Project
Step 1 – Clone Project
cd task-manager-api
Step 2 – Create Virtual Environment
Windows:
python -m venv venv
venv\Scripts\activate



Step 3 – Install Requirements
pip install -r requirements.txt
Step 4 – Run Migrations
python manage.py makemigrations
python manage.py migrate
Step 5 – Run Server
python manage.py runserver

------------------Server will start at:

http://127.0.0.1:8000/
 Authentication Process

This project uses JWT token authentication.
 Register User
POST request to:
/api/register/

Example body:

{
  "username": "admin",
  "password": "admin"
}
 Login and Get Token

POST request to:

/api/token/

Body:

{
  "username": "testuser",
  "password": "test123"
}

You will get:

{
  "refresh": "refresh_token_here",
  "access": "access_token_here"
}
 How To Use Token

In every protected API, add header:

Authorization: Bearer _access_token

Then only API will work.

 Task APIs
Method	URL	Work
GET	/api/tasks/	Show all your tasks
POST	/api/tasks/	Create new task
GET	/api/tasks/{id}/	Get single task
PUT	/api/tasks/{id}/	Update task
DELETE	/api/tasks/{id}/	Delete task

Note: User can only access their own tasks.

 Filtering Example

If you want only completed tasks:

/api/tasks/?completed=true
 Pagination



For next page:
/api/tasks/?page=2
 Swagger Documentation

You can test all APIs in browser here:

http://127.0.0.1:8000/swagger/

Very easy to test from there.
 Running Tests
To run unit tests:
python manage.py test
If everything correct, tests will pass.


 -----------------Security

Only authenticated user can create/update/delete.
Users cannot see other users' tasks.
JWT based authentication used.

Thank you 
Arun