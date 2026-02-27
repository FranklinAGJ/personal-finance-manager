"""
Sample Data Generator
Creates sample transactions for testing the finance management system
"""

from finance_manager import FinanceManager
from datetime import datetime, timedelta
import random


def generate_sample_data():
    """Generate sample transactions"""
    
    manager = FinanceManager('finance_data.json')
    
    # Clear existing data
    manager.transactions = []
    manager.next_id = 1
    
    print("Generating sample data...\n")
    
    # Sample income transactions
    income_data = [
        (50000, 'Salary', 'Monthly salary - January'),
        (50000, 'Salary', 'Monthly salary - February'),
        (5000, 'Other', 'Freelance project payment'),
        (2000, 'Other', 'Gift from parents'),
    ]
    
    # Sample expense transactions
    expense_data = [
        (5000, 'Food', 'Grocery shopping'),
        (3000, 'Food', 'Restaurant bills'),
        (2500, 'Food', 'Monthly provisions'),
        (8000, 'Travel', 'Fuel expenses'),
        (3000, 'Travel', 'Bus/Metro pass'),
        (2000, 'Travel', 'Cab rides'),
        (5000, 'Bills', 'Electricity bill'),
        (1500, 'Bills', 'Internet bill'),
        (1000, 'Bills', 'Mobile recharge'),
        (3000, 'Bills', 'Water bill'),
        (8000, 'Shopping', 'Clothing'),
        (5000, 'Shopping', 'Electronics'),
        (2000, 'Shopping', 'Books'),
        (1500, 'Other', 'Medical expenses'),
        (2000, 'Other', 'Entertainment'),
    ]
    
    # Add income transactions
    base_date = datetime.now() - timedelta(days=60)
    
    for i, (amount, category, description) in enumerate(income_data):
        date = (base_date + timedelta(days=i*15)).strftime('%Y-%m-%d %H:%M:%S')
        transaction = type('Transaction', (), {
            'id': manager.next_id,
            'type': 'income',
            'amount': amount,
            'category': category,
            'description': description,
            'date': date,
            'to_dict': lambda self: {
                'id': self.id,
                'type': self.type,
                'amount': self.amount,
                'category': self.category,
                'description': self.description,
                'date': self.date
            }
        })()
        
        manager.transactions.append(transaction)
        manager.next_id += 1
        print(f"✓ Added income: {description} - ₹{amount}")
    
    # Add expense transactions
    for i, (amount, category, description) in enumerate(expense_data):
        date = (base_date + timedelta(days=random.randint(1, 60))).strftime('%Y-%m-%d %H:%M:%S')
        transaction = type('Transaction', (), {
            'id': manager.next_id,
            'type': 'expense',
            'amount': amount,
            'category': category,
            'description': description,
            'date': date,
            'to_dict': lambda self: {
                'id': self.id,
                'type': self.type,
                'amount': self.amount,
                'category': self.category,
                'description': self.description,
                'date': self.date
            }
        })()
        
        manager.transactions.append(transaction)
        manager.next_id += 1
        print(f"✓ Added expense: {description} - ₹{amount}")
    
    # Save data
    manager.save_data()
    
    print(f"\n{'='*60}")
    print("Sample data generated successfully!")
    print(f"{'='*60}")
    print(f"\nTotal Income:    ₹{manager.get_total_income():,.2f}")
    print(f"Total Expenses:  ₹{manager.get_total_expenses():,.2f}")
    print(f"Balance:         ₹{manager.get_balance():,.2f}")
    print(f"\nData saved to: finance_data.json")
    print(f"Total transactions: {len(manager.transactions)}\n")


if __name__ == "__main__":
    generate_sample_data()
