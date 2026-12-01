
from datetime import date
from decimal import Decimal, InvalidOperation
from app.models import User, Transaction, Budget
from flask import (
    Blueprint, render_template, request,
    redirect, url_for, flash
)
from flask_login import (
    login_user, logout_user, login_required, current_user
)
from sqlalchemy import or_, func

from app.extensions import db
from app.models import User, Transaction

main = Blueprint("main", __name__)


# HOME
@main.route("/")
def home():
    if current_user.is_authenticated:
        return redirect(url_for("main.dashboard"))

    return redirect(url_for("main.login"))


# REGISTER
@main.route("/register", methods=["GET", "POST"])
def register():
    if current_user.is_authenticated:
        return redirect(url_for("main.dashboard"))

    if request.method == "POST":
        username = request.form.get("username", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        if not username or not email or not password:
            flash("All fields are required.", "danger")
            return redirect(url_for("main.register"))

        if len(password) < 8:
            flash("Password must contain at least 8 characters.", "danger")
            return redirect(url_for("main.register"))

        existing_user = User.query.filter(
            or_(
                User.username == username,
                User.email == email
            )
        ).first()

        if existing_user:
            flash("Username or email already exists.", "danger")
            return redirect(url_for("main.register"))

        user = User(username=username, email=email)
        user.set_password(password)

        db.session.add(user)
        db.session.commit()

        flash("Account created successfully! Please log in.", "success")
        return redirect(url_for("main.login"))

    return render_template("register.html")


# LOGIN
@main.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("main.dashboard"))

    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        user = User.query.filter_by(email=email).first()

        if user and user.check_password(password):
            login_user(user)
            flash("Welcome back!", "success")
            return redirect(url_for("main.dashboard"))

        flash("Invalid email or password.", "danger")

    return render_template("login.html")


# LOGOUT
@main.route("/logout", methods=["POST"])
@login_required
def logout():
    logout_user()
    flash("You have been logged out.", "success")
    return redirect(url_for("main.login"))


# DASHBOARD
@main.route("/dashboard")
@login_required
def dashboard():

    transactions = Transaction.query.filter_by(
        user_id=current_user.id
    ).order_by(
        Transaction.transaction_date.desc(),
        Transaction.id.desc()
    ).all()

    income = db.session.query(
        func.coalesce(func.sum(Transaction.amount), 0)
    ).filter_by(
        user_id=current_user.id,
        transaction_type="income"
    ).scalar()

    expenses = db.session.query(
        func.coalesce(func.sum(Transaction.amount), 0)
    ).filter_by(
        user_id=current_user.id,
        transaction_type="expense"
    ).scalar()

    income = Decimal(str(income))
    expenses = Decimal(str(expenses))
    balance = income - expenses

    return render_template(
        "dashboard.html",
        transactions=transactions,
        income=income,
        expenses=expenses,
        balance=balance
    )


# ADD TRANSACTION
@main.route("/add-transaction", methods=["GET", "POST"])
@login_required
def add_transaction():

    if request.method == "POST":

        title = request.form.get("title", "").strip()
        amount_input = request.form.get("amount", "").strip()
        transaction_type = request.form.get("transaction_type")
        category = request.form.get("category", "").strip()
        transaction_date = request.form.get("transaction_date")
        notes = request.form.get("notes", "").strip()

        if not title or not category or not amount_input:
            flash("Please fill in all required fields.", "danger")
            return redirect(url_for("main.add_transaction"))

        if transaction_type not in ("income", "expense"):
            flash("Invalid transaction type.", "danger")
            return redirect(url_for("main.add_transaction"))

        try:
            amount = Decimal(amount_input)

            if (
                not amount.is_finite()
                or amount <= 0
                or amount > Decimal("9999999999.99")
                or amount.as_tuple().exponent < -2
            ):
                raise InvalidOperation

        except InvalidOperation:
            flash("Enter a valid positive amount with up to 2 decimal places.", "danger")
            return redirect(url_for("main.add_transaction"))

        try:
            selected_date = date.fromisoformat(transaction_date)
        except (ValueError, TypeError):
            flash("Enter a valid transaction date.", "danger")
            return redirect(url_for("main.add_transaction"))

        transaction = Transaction(
            title=title,
            amount=amount,
            transaction_type=transaction_type,
            category=category,
            transaction_date=selected_date,
            notes=notes,
            user_id=current_user.id
        )

        db.session.add(transaction)
        db.session.commit()

        flash("Transaction added successfully!", "success")
        return redirect(url_for("main.dashboard"))

    return render_template(
        "add_transaction.html",
        today=date.today().isoformat()
    )

# EDIT TRANSACTION
@main.route("/edit-transaction/<int:transaction_id>", methods=["GET", "POST"])
@login_required
def edit_transaction(transaction_id):

    transaction = Transaction.query.filter_by(
        id=transaction_id,
        user_id=current_user.id
    ).first_or_404()

    if request.method == "POST":
        title = request.form.get("title", "").strip()
        amount_input = request.form.get("amount", "").strip()
        transaction_type = request.form.get("transaction_type")
        category = request.form.get("category", "").strip()
        transaction_date = request.form.get("transaction_date")
        notes = request.form.get("notes", "").strip()

        if not title or not category or not amount_input:
            flash("Please fill in all required fields.", "danger")
            return redirect(url_for(
                "main.edit_transaction",
                transaction_id=transaction.id
            ))

        if transaction_type not in ("income", "expense"):
            flash("Invalid transaction type.", "danger")
            return redirect(url_for(
                "main.edit_transaction",
                transaction_id=transaction.id
            ))

        try:
            amount = Decimal(amount_input)

            if (
                not amount.is_finite()
                or amount <= 0
                or amount > Decimal("9999999999.99")
                or amount.as_tuple().exponent < -2
            ):
                raise InvalidOperation

        except InvalidOperation:
            flash("Enter a valid positive amount with up to 2 decimal places.", "danger")
            return redirect(url_for(
                "main.edit_transaction",
                transaction_id=transaction.id
            ))

        try:
            selected_date = date.fromisoformat(transaction_date)
        except (ValueError, TypeError):
            flash("Enter a valid transaction date.", "danger")
            return redirect(url_for(
                "main.edit_transaction",
                transaction_id=transaction.id
            ))

        transaction.title = title
        transaction.amount = amount
        transaction.transaction_type = transaction_type
        transaction.category = category
        transaction.transaction_date = selected_date
        transaction.notes = notes

        db.session.commit()

        flash("Transaction updated successfully!", "success")
        return redirect(url_for("main.dashboard"))

    return render_template(
        "edit_transaction.html",
        transaction=transaction
    )


# DELETE TRANSACTION
@main.route("/delete-transaction/<int:transaction_id>", methods=["POST"])
@login_required
def delete_transaction(transaction_id):

    transaction = Transaction.query.filter_by(
        id=transaction_id,
        user_id=current_user.id
    ).first_or_404()

    db.session.delete(transaction)
    db.session.commit()

    flash("Transaction deleted successfully.", "success")

    return redirect(url_for("main.dashboard"))


# MONTHLY BUDGETS
@main.route("/budgets", methods=["GET", "POST"])
@login_required
def budgets():

    today = date.today()

    categories = [
        "Food", "Shopping", "Travel",
        "Bills", "Education", "Other"
    ]

    if request.method == "POST":

        category = request.form.get("category", "").strip()
        amount_input = request.form.get("monthly_limit", "").strip()

        if category not in categories:
            flash("Please select a valid category.", "danger")
            return redirect(url_for("main.budgets"))

        try:
            limit = Decimal(amount_input)

            if (
                not limit.is_finite()
                or limit <= 0
                or limit > Decimal("9999999999.99")
                or limit.as_tuple().exponent < -2
            ):
                raise InvalidOperation

        except (InvalidOperation, ValueError):
            flash("Enter a valid budget amount.", "danger")
            return redirect(url_for("main.budgets"))

        existing_budget = Budget.query.filter_by(
            user_id=current_user.id,
            category=category,
            month=today.month,
            year=today.year
        ).first()

        if existing_budget:
            existing_budget.monthly_limit = limit
            flash("Budget updated successfully!", "success")
        else:
            new_budget = Budget(
                category=category,
                monthly_limit=limit,
                month=today.month,
                year=today.year,
                user_id=current_user.id
            )
            db.session.add(new_budget)
            flash("Budget created successfully!", "success")

        db.session.commit()
        return redirect(url_for("main.budgets"))

    monthly_budgets = Budget.query.filter_by(
        user_id=current_user.id,
        month=today.month,
        year=today.year
    ).all()

    budget_data = []

    for budget in monthly_budgets:

        spent = db.session.query(
            func.coalesce(func.sum(Transaction.amount), 0)
        ).filter(
            Transaction.user_id == current_user.id,
            Transaction.category == budget.category,
            Transaction.transaction_type == "expense",
            func.strftime(
                "%m", Transaction.transaction_date
            ) == f"{today.month:02d}",
            func.strftime(
                "%Y", Transaction.transaction_date
            ) == str(today.year)
        ).scalar()

        spent = Decimal(str(spent))
        limit = Decimal(str(budget.monthly_limit))

        remaining = limit - spent
        percentage = float((spent / limit) * 100)

        budget_data.append({
            "category": budget.category,
            "monthly_limit": limit,
            "spent": spent,
            "remaining": remaining,
            "percentage": percentage
        })

    return render_template(
        "budgets.html",
        budgets=budget_data,
        categories=categories
    )
