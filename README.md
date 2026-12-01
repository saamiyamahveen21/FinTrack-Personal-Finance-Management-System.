# FinTrack – Personal Finance Management System

FinTrack is a web-based personal finance management application built using Python, Flask, and SQLite. It helps users manage their income, track expenses, organize transactions, and monitor monthly budgets through a clean and interactive dashboard.

## Features

- **User Authentication** – Secure user registration, login, and logout.
- **Dashboard** – View total income, expenses, and current balance.
- **Transaction Management** – Add, edit, and delete financial transactions.
- **Income & Expense Tracking** – Categorize and monitor financial activities.
- **Monthly Budget Management** – Set monthly spending limits and track expenses against budgets.
- **Visual Analytics** – Interactive charts for understanding financial activity.
- **Database Integration** – Store user and transaction data using SQLite.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web framework |
| SQLite | Database |
| Flask-SQLAlchemy | Database ORM |
| Flask-Login | User authentication |
| Flask-WTF | CSRF protection |
| HTML5 | Page structure |
| CSS3 | Styling and responsive design |
| JavaScript | Frontend interactions |
| Chart.js | Data visualization |

## Project Structure

```text
FinTrack/
│
├── app/
│   ├── __init__.py
│   ├── config.py
│   ├── extensions.py
│   ├── models.py
│   ├── routes.py
│   │
│   ├── static/
│   │   ├── css/
│   │   └── js/
│   │
│   └── templates/
│       ├── dashboard.html
│       ├── add_transaction.html
│       ├── edit_transaction.html
│       ├── budgets.html
│       ├── login.html
│       └── register.html
│
├── run.py
├── requirements.txt
├── .env
└── .gitignore
```

## Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/FinTrack.git
cd FinTrack
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

**Windows:**

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the root directory and add:

```env
SECRET_KEY=your-secret-key-here
```

Generate a secure secret key using:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

Use the generated value as your `SECRET_KEY`.

### 6. Run the application

```bash
python run.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000/
```

## Learning Outcomes

Working on FinTrack helped me gain practical experience in:

- Building web applications using Flask.
- Implementing user authentication.
- Performing CRUD operations.
- Designing and managing relational databases.
- Integrating frontend templates with backend functionality.
- Working with financial data and visualizing it through charts.

## Future Improvements

- Export financial reports as CSV or PDF.
- Add advanced monthly and yearly analytics.
- Introduce recurring transaction support.
- Improve financial insights and reporting.

## Author

**Saamiya Mahveen**

GitHub: [@saamiyamahveen21](https://github.com/saamiyamahveen21)

LinkedIn: [Saamiya Mahveen](https://linkedin.com/in/saamiya-mahveen-73b462332)

---

*FinTrack – Track your money. Understand your spending. Manage your finances.*
