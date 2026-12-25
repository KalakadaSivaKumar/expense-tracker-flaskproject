from datetime import date
from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from sqlalchemy import func
from app import db
from app.models import Expense

expenses_bp = Blueprint("expenses", __name__)

@expenses_bp.route("/")
@login_required
def dashboard():
    expenses = Expense.query.filter_by(user_id=current_user.id).order_by(Expense.expense_date.desc()).all()
    total = db.session.query(func.coalesce(func.sum(Expense.amount), 0)).filter_by(user_id=current_user.id).scalar()
    category_totals = db.session.query(Expense.category, func.sum(Expense.amount)).filter_by(user_id=current_user.id).group_by(Expense.category).all()
    return render_template("dashboard.html", expenses=expenses, total=total, category_totals=category_totals)

@expenses_bp.route("/expense/add", methods=["GET", "POST"])
@login_required
def add_expense():
    if request.method == "POST":
        try:
            amount = float(request.form.get("amount", "0"))
            expense_date = date.fromisoformat(request.form.get("expense_date", ""))
            title = request.form.get("title", "").strip()
            category = request.form.get("category", "").strip()
            if amount <= 0 or not title or not category:
                raise ValueError()
            item = Expense(title=title, amount=amount, category=category, expense_date=expense_date,
                           notes=request.form.get("notes", "").strip(), user_id=current_user.id)
            db.session.add(item)
            db.session.commit()
            flash("Expense added.", "success")
            return redirect(url_for("expenses.dashboard"))
        except (ValueError, TypeError):
            flash("Please enter valid expense details and a positive amount.", "error")
    return render_template("expense_form.html", expense=None)

@expenses_bp.route("/expense/<int:expense_id>/edit", methods=["GET", "POST"])
@login_required
def edit_expense(expense_id):
    item = Expense.query.filter_by(id=expense_id, user_id=current_user.id).first_or_404()
    if request.method == "POST":
        try:
            amount = float(request.form.get("amount", "0"))
            if amount <= 0:
                raise ValueError()
            item.title = request.form.get("title", "").strip()
            item.amount = amount
            item.category = request.form.get("category", "").strip()
            item.expense_date = date.fromisoformat(request.form.get("expense_date", ""))
            item.notes = request.form.get("notes", "").strip()
            db.session.commit()
            flash("Expense updated.", "success")
            return redirect(url_for("expenses.dashboard"))
        except (ValueError, TypeError):
            flash("Please enter valid expense details.", "error")
    return render_template("expense_form.html", expense=item)

@expenses_bp.route("/expense/<int:expense_id>/delete", methods=["POST"])
@login_required
def delete_expense(expense_id):
    item = Expense.query.filter_by(id=expense_id, user_id=current_user.id).first_or_404()
    db.session.delete(item)
    db.session.commit()
    flash("Expense deleted.", "success")
    return redirect(url_for("expenses.dashboard"))
