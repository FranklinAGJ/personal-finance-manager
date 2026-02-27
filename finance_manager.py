"""
Personal Finance Management System
Core module containing all business logic and data management
"""

import json
import os
from datetime import datetime
from typing import List, Dict, Optional


class Transaction:
    """Represents a single financial transaction"""
    
    def __init__(self, trans_id: int, trans_type: str, amount: float, 
                 category: str, description: str, date: str):
        self.id = trans_id
        self.type = trans_type  # 'income' or 'expense'
        self.amount = amount
        self.category = category
        self.description = description
        self.date = date
    
    def to_dict(self) -> Dict:
        """Convert transaction to dictionary for JSON storage"""
        return {
            'id': self.id,
            'type': self.type,
            'amount': self.amount,
            'category': self.category,
            'description': self.description,
            'date': self.date
        }
    
    @staticmethod
    def from_dict(data: Dict) -> 'Transaction':
        """Create transaction from dictionary"""
        return Transaction(
            data['id'], data['type'], data['amount'],
            data['category'], data['description'], data['date']
        )


class FinanceManager:
    """Main class for managing personal finances"""
    
    # Define available categories
    EXPENSE_CATEGORIES = ['Food', 'Travel', 'Bills', 'Shopping', 'Other']
    INCOME_CATEGORIES = ['Salary', 'Other']
    
    def __init__(self, data_file: str = 'finance_data.json'):
        self.data_file = data_file
        self.transactions: List[Transaction] = []
        self.next_id = 1
        self.load_data()
    
    def load_data(self):
        """Load transactions from JSON file"""
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r') as f:
                    data = json.load(f)
                    self.transactions = [Transaction.from_dict(t) for t in data['transactions']]
                    self.next_id = data.get('next_id', 1)
            except Exception as e:
                print(f"Error loading data: {e}")
                self.transactions = []
                self.next_id = 1
    
    def save_data(self):
        """Save transactions to JSON file"""
        try:
            data = {
                'transactions': [t.to_dict() for t in self.transactions],
                'next_id': self.next_id
            }
            with open(self.data_file, 'w') as f:
                json.dump(data, f, indent=4)
        except Exception as e:
            print(f"Error saving data: {e}")
    
    def add_income(self, amount: float, category: str, description: str) -> bool:
        """Add income transaction"""
        try:
            if amount <= 0:
                raise ValueError("Amount must be positive")
            
            transaction = Transaction(
                self.next_id,
                'income',
                amount,
                category,
                description,
                datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            )
            self.transactions.append(transaction)
            self.next_id += 1
            self.save_data()
            return True
        except Exception as e:
            print(f"Error adding income: {e}")
            return False
    
    def add_expense(self, amount: float, category: str, description: str) -> bool:
        """Add expense transaction"""
        try:
            if amount <= 0:
                raise ValueError("Amount must be positive")
            
            transaction = Transaction(
                self.next_id,
                'expense',
                amount,
                category,
                description,
                datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            )
            self.transactions.append(transaction)
            self.next_id += 1
            self.save_data()
            return True
        except Exception as e:
            print(f"Error adding expense: {e}")
            return False
    
    def get_all_transactions(self) -> List[Transaction]:
        """Get all transactions sorted by date (newest first)"""
        return sorted(self.transactions, key=lambda x: x.date, reverse=True)
    
    def get_total_income(self) -> float:
        """Calculate total income"""
        return sum(t.amount for t in self.transactions if t.type == 'income')
    
    def get_total_expenses(self) -> float:
        """Calculate total expenses"""
        return sum(t.amount for t in self.transactions if t.type == 'expense')
    
    def get_balance(self) -> float:
        """Calculate remaining balance"""
        return self.get_total_income() - self.get_total_expenses()
    
    def get_expense_summary(self) -> Dict[str, float]:
        """Get expense summary by category"""
        summary = {}
        for transaction in self.transactions:
            if transaction.type == 'expense':
                category = transaction.category
                summary[category] = summary.get(category, 0) + transaction.amount
        return summary
    
    def search_transactions(self, keyword: str) -> List[Transaction]:
        """Search transactions by description or category"""
        keyword = keyword.lower()
        results = [
            t for t in self.transactions
            if keyword in t.description.lower() or keyword in t.category.lower()
        ]
        return sorted(results, key=lambda x: x.date, reverse=True)
    
    def delete_transaction(self, trans_id: int) -> bool:
        """Delete transaction by ID"""
        for i, transaction in enumerate(self.transactions):
            if transaction.id == trans_id:
                self.transactions.pop(i)
                self.save_data()
                return True
        return False
    
    def get_monthly_report(self, year: int, month: int) -> Dict:
        """Get financial report for a specific month"""
        monthly_transactions = [
            t for t in self.transactions
            if t.date.startswith(f"{year}-{month:02d}")
        ]
        
        income = sum(t.amount for t in monthly_transactions if t.type == 'income')
        expenses = sum(t.amount for t in monthly_transactions if t.type == 'expense')
        
        expense_by_category = {}
        for t in monthly_transactions:
            if t.type == 'expense':
                expense_by_category[t.category] = expense_by_category.get(t.category, 0) + t.amount
        
        return {
            'month': f"{year}-{month:02d}",
            'total_income': income,
            'total_expenses': expenses,
            'balance': income - expenses,
            'expense_by_category': expense_by_category,
            'transaction_count': len(monthly_transactions)
        }
