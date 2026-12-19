# 💰 Expense Tracker API

## 📌 About the Project

Expense Tracker is a personal finance management REST API built using **Python, Django, and Django REST Framework**. It helps users manage their income and expenses, organize expenses into categories, and monitor their available balance.

The application provides secure user authentication using JWT tokens and ensures that each user can access and manage only their own financial records.

## 🚀 Features

- **User Registration:** Register new users with personal details.
- **User Authentication:** Secure login using JWT authentication.
- **Token Management:** Access and refresh token functionality.
- **Income Management:** Add and view income records.
- **Expense Management:** Record and manage daily expenses.
- **Category Management:** Organize expenses into different categories.
- **Dashboard:** View total income, total expenses, and available balance.
- **User-Specific Data:** Each user can access their own financial information.
- **API Testing:** Tested endpoints using Postman.

## 🛠️ Technologies Used

- Python
- Django
- Django REST Framework (DRF)
- Django REST Framework Simple JWT
- SQLite Database
- Postman
- VS Code

## 📂 Project Structure

```text
TRACKER/
│
├── config/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── expense/
│   ├── migrations/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   └── tests.py
│
├── manage.py
└── db.sqlite3
```

## 📊 Database Models

The project contains four main models:

### 1. User
Stores user information such as:
- Username
- Email
- Password
- Phone Number
- City
- Date Joined
- Active Status

### 2. Category
Stores expense categories to organize spending.

### 3. Income
Stores income records with:
- Title
- Amount
- User
- Date

### 4. Expense
Stores expense records with:
- Title
- Amount
- Category
- User
- Date

## 🔐 Authentication

The project uses JWT (JSON Web Token) authentication through Simple JWT.

Authentication workflow:

1. Register a new account.
2. Login using username and password.
3. Receive access and refresh tokens.
4. Use the access token to access protected APIs.
5. Send the token in the Authorization header.

**Authorization Header:**

```text
Authorization: Bearer <access_token>
```

## 🔗 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/register/` | Register a new user |
| POST | `/login/` | User login and token generation |
| GET, POST | `/category/` | View and create categories |
| GET, POST | `/income/` | View and add income |
| GET, POST | `/expense/` | View and add expenses |
| GET | `/dashboard/` | View financial summary |

## 📈 Dashboard

The dashboard calculates:

- **Total Income:** Sum of all income records.
- **Total Expense:** Sum of all expense records.
- **Available Balance:** Total Income - Total Expense.

Example Response:

```json
{
    "total_income": 30000.0,
    "total_expense": 1000.0,
    "balance": 29000.0
}
```

## ⚙️ Installation & Setup

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Navigate to the Project

```bash
cd TRACKER
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate Virtual Environment

For Windows:

```bash
venv\Scripts\activate
```

### Step 5: Install Dependencies

```bash
pip install django djangorestframework djangorestframework-simplejwt
```

### Step 6: Apply Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 7: Run the Development Server

```bash
python manage.py runserver
```

The application will be available at:

`http://127.0.0.1:8000/`

## 🧪 API Testing

All API endpoints were tested using **Postman**.

Testing includes:
- User registration and login.
- JWT token generation and authentication.
- Adding and retrieving income.
- Adding and retrieving expenses.
- Category management.
- Dashboard calculations.
- Authentication and authorization checks.

## 🎯 Project Objective

The main objective of this project is to develop a secure and efficient personal finance management system while gaining practical experience in Django REST Framework, API development, database relationships, serializers, authentication, and backend development.

## 👩‍💻 Author

**Shagufta Khadija**

B.Tech – Data Science


---

⭐ If you find this project useful, consider giving it a star!
