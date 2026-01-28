
# Library Management Web Application


## Project Description

This is a server-rendered Library Management Web Application built using Flask.
It implements JWT-based authentication and role-based authorization.


## Features

### Admin

* Login
* Add books
* View all books

### Member

* Login
* View available books


## Technologies Used

* Python (Flask)
* JWT (PyJWT)
* SQLite3
* HTML (Jinja2)


## Project Structure


Library-Web-App
├── app.py
├── auth.py
├── admin.py
├── member.py
├── database.py
├── requirements.txt
├── templates/
└── README.md



## How to Run

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Open in browser:

```
http://127.0.0.1:5000/login
```


## Authentication & Authorization

* Passwords are hashed using bcrypt
* JWT is generated on login and stored in HTTP-only cookies
* Role-based access control is enforced on routes



