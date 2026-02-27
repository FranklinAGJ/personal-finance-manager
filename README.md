# Personal Finance Management System

A web-based personal finance management application built with Flask. Track income, expenses, view reports, and visualize spending patterns.

## 🌟 Features

- ✅ Add and track income transactions
- ✅ Add and track expense transactions
- ✅ View all transactions with search functionality
- ✅ Real-time financial dashboard
- ✅ Expense distribution pie chart
- ✅ Monthly financial reports
- ✅ Category-wise expense analysis
- ✅ Delete transactions
- ✅ Persistent data storage (JSON)
- ✅ Responsive web design

## 📊 Categories

**Income:** Salary, Other  
**Expenses:** Food, Travel, Bills, Shopping, Other

## 🚀 Live Demo

Deploy to Render: [![Deploy to Render](https://render.com/images/deploy-to-render-button.svg)](https://render.com/deploy)

## 💻 Local Development

### Prerequisites
- Python 3.7+
- pip

### Installation

1. Clone the repository:
```bash
git clone <your-repo-url>
cd personal-finance-manager
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Generate sample data (optional):
```bash
python sample_data_generator.py
```

4. Run the application:
```bash
python app.py
```

5. Open browser and visit:
```
http://localhost:5000
```

## 🌐 Deploy to Render

### Method 1: One-Click Deploy
1. Click the "Deploy to Render" button above
2. Connect your GitHub account
3. Click "Create Web Service"
4. Wait for deployment to complete

### Method 2: Manual Deploy
1. Push code to GitHub
2. Go to [Render Dashboard](https://dashboard.render.com/)
3. Click "New +" → "Web Service"
4. Connect your repository
5. Configure:
   - **Name:** personal-finance-manager
   - **Environment:** Python 3
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn app:app`
6. Click "Create Web Service"

## 📁 Project Structure

```
personal-finance-manager/
├── app.py                      # Flask application
├── finance_manager.py          # Core business logic
├── sample_data_generator.py    # Sample data generator
├── requirements.txt            # Python dependencies
├── render.yaml                 # Render deployment config
├── templates/                  # HTML templates
│   ├── base.html
│   ├── index.html
│   ├── transactions.html
│   ├── add_income.html
│   ├── add_expense.html
│   ├── search.html
│   └── reports.html
└── static/                     # Static files
    └── css/
        └── style.css
```

## 🎯 Usage

### Dashboard
- View total income, expenses, and balance
- See expense distribution chart
- View recent transactions

### Add Income/Expense
1. Click "Add Income" or "Add Expense" in navigation
2. Fill in amount, category, and description
3. Click submit

### View Transactions
- Click "Transactions" to see all records
- Use search bar to find specific transactions
- Delete unwanted transactions

### Monthly Reports
1. Click "Reports" in navigation
2. Select year and month
3. View detailed financial report

## 🛠️ Technologies Used

- **Backend:** Flask (Python)
- **Frontend:** HTML5, CSS3, JavaScript
- **Charts:** Chart.js
- **Data Storage:** JSON
- **Deployment:** Render
- **Server:** Gunicorn

## 📝 API Endpoints

- `GET /` - Dashboard
- `GET /transactions` - All transactions
- `GET /add-income` - Add income form
- `POST /add-income` - Submit income
- `GET /add-expense` - Add expense form
- `POST /add-expense` - Submit expense
- `POST /delete/<id>` - Delete transaction
- `GET /search?keyword=<term>` - Search transactions
- `GET /reports?year=<y>&month=<m>` - Monthly report
- `GET /api/expense-data` - Expense data JSON

## 🔒 Environment Variables

- `SECRET_KEY` - Flask secret key (auto-generated on Render)
- `PORT` - Server port (default: 5000)

## 📱 Responsive Design

The application is fully responsive and works on:
- Desktop computers
- Tablets
- Mobile phones

## 🎓 Educational Purpose

This project is suitable for:
- Final year diploma students
- Degree students
- Learning Flask web development
- Understanding OOP in Python
- Portfolio projects

## 🤝 Contributing

Feel free to fork, modify, and use for your projects!

## 📄 License

Free to use for educational purposes.

## 👨‍💻 Author

Student Project - Personal Finance Management System

---

**Happy Coding! 💰**
