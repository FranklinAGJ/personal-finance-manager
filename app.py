"""
Personal Finance Management System - Web Application
Flask-based web app suitable for Render deployment
"""

from flask import Flask, render_template, request, jsonify, redirect, url_for
from finance_manager import FinanceManager
from datetime import datetime
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-secret-key-change-in-production')

# Initialize finance manager
manager = FinanceManager()


@app.route('/')
def index():
    """Home page with dashboard"""
    total_income = manager.get_total_income()
    total_expenses = manager.get_total_expenses()
    balance = manager.get_balance()
    transactions = manager.get_all_transactions()[:10]  # Latest 10
    expense_summary = manager.get_expense_summary()
    
    return render_template('index.html',
                         total_income=total_income,
                         total_expenses=total_expenses,
                         balance=balance,
                         transactions=transactions,
                         expense_summary=expense_summary)


@app.route('/transactions')
def transactions():
    """View all transactions"""
    all_transactions = manager.get_all_transactions()
    return render_template('transactions.html', transactions=all_transactions)


@app.route('/add-income', methods=['GET', 'POST'])
def add_income():
    """Add income transaction"""
    if request.method == 'POST':
        try:
            amount = float(request.form['amount'])
            category = request.form['category']
            description = request.form['description']
            
            if manager.add_income(amount, category, description):
                return redirect(url_for('index'))
            else:
                return render_template('add_income.html',
                                     categories=manager.INCOME_CATEGORIES,
                                     error="Failed to add income")
        except ValueError:
            return render_template('add_income.html',
                                 categories=manager.INCOME_CATEGORIES,
                                 error="Invalid amount")
    
    return render_template('add_income.html', categories=manager.INCOME_CATEGORIES)


@app.route('/add-expense', methods=['GET', 'POST'])
def add_expense():
    """Add expense transaction"""
    if request.method == 'POST':
        try:
            amount = float(request.form['amount'])
            category = request.form['category']
            description = request.form['description']
            
            if manager.add_expense(amount, category, description):
                return redirect(url_for('index'))
            else:
                return render_template('add_expense.html',
                                     categories=manager.EXPENSE_CATEGORIES,
                                     error="Failed to add expense")
        except ValueError:
            return render_template('add_expense.html',
                                 categories=manager.EXPENSE_CATEGORIES,
                                 error="Invalid amount")
    
    return render_template('add_expense.html', categories=manager.EXPENSE_CATEGORIES)


@app.route('/delete/<int:trans_id>', methods=['POST'])
def delete_transaction(trans_id):
    """Delete transaction"""
    manager.delete_transaction(trans_id)
    return redirect(request.referrer or url_for('index'))


@app.route('/search')
def search():
    """Search transactions"""
    keyword = request.args.get('keyword', '')
    results = manager.search_transactions(keyword) if keyword else []
    return render_template('search.html', keyword=keyword, results=results)


@app.route('/reports')
def reports():
    """Monthly reports"""
    year = request.args.get('year', datetime.now().year, type=int)
    month = request.args.get('month', datetime.now().month, type=int)
    
    report = manager.get_monthly_report(year, month)
    
    return render_template('reports.html', report=report, year=year, month=month)


@app.route('/api/expense-data')
def expense_data():
    """API endpoint for chart data"""
    summary = manager.get_expense_summary()
    return jsonify(summary)


if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
