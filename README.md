# 📚 Library Management System

This project is a **Library Management System backend** built with **Django and Django REST Framework (DRF)**. It provides full CRUD operations for books, user authentication, and role-based access control for admin and users.

---

## ✨ Key Features

### Authentication & Users

* JWT-based authentication using DRF SimpleJWT
* User registration with email confirmation
* Role-based access control (User, Admin, SuperUser)
* Update profile and password management

### Books Management

* Create, view, update, delete books (Admin only)
* Upload book files (PDF)
* List all available books
* Retrieve book details

### DRF Features

* Serializers for data validation
* Generic Views (`ListAPIView`, `RetrieveAPIView`, `CreateAPIView`, `UpdateAPIView`, `DestroyAPIView`)
* Permission classes for role-based access
* Filtering and search for books
* API documentation via OpenAPI/Swagger (drf-spectacular)

### API Responses

* Unified API response format using `MyResponse`

---

## 🔹 API Endpoints Overview

| Endpoint              | Method         | Description                                              |
| --------------------- | -------------- | -------------------------------------------------------- |
| `/api/register/`      | POST           | Register a new user and send confirmation email          |
| `/api/login/`         | POST           | Obtain JWT token                                         |
| `/api/token/refresh/` | POST           | Refresh JWT token                                        |
| `/api/users/me/`      | GET/PUT        | Get or update logged-in user info                        |
| `/api/books/`         | GET/POST       | List all books or create a new book (admin only)         |
| `/api/books/<id>/`    | GET/PUT/DELETE | Retrieve, update, or delete a specific book (admin only) |

*Note:* Permissions ensure that only authorized users can perform admin operations.

---

## 🛠 Tech Stack

* **Python 3.10+**
* **Django 4.x**
* **Django REST Framework**
* **PostgreSQL / SQLite**
* **JWT Authentication (SimpleJWT)**
* **drf-spectacular** for API documentation
* **Git / GitHub**

---

## 📁 Project Structure

```
Library-Managment-System/
├── api/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   └── permissions.py
├── config/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── media/
├── manage.py
├── requirements.txt
└── README.md
```

---

## 🔑 Environment Variables (.env)

```
DEBUG=True
SECRET_KEY=your_secret_key
DATABASE_URL=postgres://user:password@localhost:5432/db_name
EMAIL_HOST_USER=your_email
EMAIL_HOST_PASSWORD=your_email_password
```

---

## 👤 User Flow

1. User registers via `/api/register/` and confirms email
2. User logs in via `/api/login/` to obtain JWT token
3. User can view books and download PDFs
4. Admin can create, update, and delete books
5. JWT tokens manage authentication and role-based access

---

## 📄 License

Private project, intended for learning and personal portfolio.

---

## 👨‍💻 Author

Developed by **Muhammadumar Umarov**
Telegram: @Muhammadumar_umarov
Python Developer
