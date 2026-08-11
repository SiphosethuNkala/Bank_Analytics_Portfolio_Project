import random
import sqlite3
from datetime import date, timedelta
import csv
import os

random.seed(42)

OUT = os.path.dirname(os.path.abspath(__file__))

first_names = ["Thabo","Naledi","Sipho","Zanele","Lerato","Kagiso","Ayanda","Nomvula","Tshepo","Palesa",
               "Bongani","Nokuthula","Mpho","Karabo","Dineo","Sibusiso","Refilwe","Vusi","Zodwa","Katlego",
               "Amahle","Thandeka","Lwazi","Ntombi","Sizwe","Precious","Andile","Boitumelo","Musa","Rethabile"]
surnames = ["Nkala","Dlamini","Khumalo","Mokoena","Nkosi","Zulu","Mahlangu","Sithole","Molefe","Mabaso",
            "Ndlovu","Radebe","Mthembu","Tshabalala","Maseko","Buthelezi","Mnguni","Skosana","Cele","Mokwena"]
provinces = ["Gauteng","Western Cape","KwaZulu-Natal","Eastern Cape","Free State","Limpopo","Mpumalanga","North West","Northern Cape"]
segments = ["Retail","Private Banking","Business Banking","Student"]
account_types = ["Cheque","Savings","Credit Card","Business Current"]
loan_types = ["Personal Loan","Vehicle Finance","Home Loan","Student Loan"]
loan_status_weights = [("Active",0.55),("Paid Up",0.30),("Default",0.10),("Written Off",0.05)]
txn_types = ["Deposit","Withdrawal","Debit Order","POS Purchase","ATM Withdrawal","Online Transfer"]

def random_date(start_year=2022, end_year=2026):
    start = date(start_year,1,1)
    end = date(end_year,6,30)
    delta = (end - start).days
    return start + timedelta(days=random.randint(0, delta))

def weighted_choice(pairs):
    r = random.random()
    cum = 0
    for val, w in pairs:
        cum += w
        if r <= cum:
            return val
    return pairs[-1][0]

# ---------- Customers ----------
customers = []
for i in range(1, 201):
    fn = random.choice(first_names)
    sn = random.choice(surnames)
    age = random.randint(19, 70)
    province = random.choice(provinces)
    segment = weighted_choice([("Retail",0.55),("Private Banking",0.10),("Business Banking",0.15),("Student",0.20)])
    join_date = random_date(2018, 2026)
    credit_score = max(300, min(850, int(random.gauss(650, 90))))
    customers.append({
        "CustomerID": i,
        "FirstName": fn,
        "LastName": sn,
        "Age": age,
        "Province": province,
        "Segment": segment,
        "JoinDate": join_date.isoformat(),
        "CreditScore": credit_score
    })

# ---------- Accounts ----------
accounts = []
acc_id = 1
for c in customers:
    n_accounts = random.choice([1,1,2,2,3])
    for _ in range(n_accounts):
        acc_type = random.choice(account_types)
        balance = round(random.uniform(-5000, 250000), 2) if acc_type != "Credit Card" else round(random.uniform(-30000, 5000), 2)
        open_date = random_date(2018, 2026)
        accounts.append({
            "AccountID": acc_id,
            "CustomerID": c["CustomerID"],
            "AccountType": acc_type,
            "Balance": balance,
            "OpenDate": open_date.isoformat()
        })
        acc_id += 1

# ---------- Loans ----------
loans = []
loan_id = 1
loan_customers = random.sample(customers, 110)
for c in loan_customers:
    loan_type = random.choice(loan_types)
    if loan_type == "Home Loan":
        amount = round(random.uniform(300000, 2000000), 2)
    elif loan_type == "Vehicle Finance":
        amount = round(random.uniform(80000, 550000), 2)
    elif loan_type == "Student Loan":
        amount = round(random.uniform(20000, 150000), 2)
    else:
        amount = round(random.uniform(5000, 120000), 2)
    rate = round(random.uniform(9.5, 22.5), 2)
    status = weighted_choice(loan_status_weights)
    issue_date = random_date(2019, 2026)
    term_months = random.choice([12,24,36,48,60,120,240])
    loans.append({
        "LoanID": loan_id,
        "CustomerID": c["CustomerID"],
        "LoanType": loan_type,
        "LoanAmount": amount,
        "InterestRate": rate,
        "TermMonths": term_months,
        "Status": status,
        "IssueDate": issue_date.isoformat()
    })
    loan_id += 1

# ---------- Transactions ----------
transactions = []
txn_id = 1
for a in accounts:
    n_txns = random.randint(3, 25)
    for _ in range(n_txns):
        ttype = random.choice(txn_types)
        if ttype in ("Deposit",):
            amount = round(random.uniform(500, 30000), 2)
        elif ttype in ("Withdrawal","ATM Withdrawal"):
            amount = -round(random.uniform(100, 8000), 2)
        elif ttype == "Debit Order":
            amount = -round(random.uniform(150, 5000), 2)
        elif ttype == "POS Purchase":
            amount = -round(random.uniform(50, 3500), 2)
        else:
            amount = round(random.uniform(-10000, 10000), 2)
        txn_date = random_date(2024, 2026)
        transactions.append({
            "TransactionID": txn_id,
            "AccountID": a["AccountID"],
            "TransactionDate": txn_date.isoformat(),
            "TransactionType": ttype,
            "Amount": amount
        })
        txn_id += 1

# ---------- Write CSVs ----------
def write_csv(name, rows, fieldnames):
    path = os.path.join(OUT, name)
    with open(path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
    print(f"wrote {path} ({len(rows)} rows)")

write_csv("customers.csv", customers, list(customers[0].keys()))
write_csv("accounts.csv", accounts, list(accounts[0].keys()))
write_csv("loans.csv", loans, list(loans[0].keys()))
write_csv("transactions.csv", transactions, list(transactions[0].keys()))

# ---------- Build SQLite DB ----------
db_path = os.path.join(OUT, "bank_analytics.db")
if os.path.exists(db_path):
    os.remove(db_path)
conn = sqlite3.connect(db_path)
cur = conn.cursor()

cur.execute("""
CREATE TABLE Customers (
    CustomerID INTEGER PRIMARY KEY,
    FirstName TEXT NOT NULL,
    LastName TEXT NOT NULL,
    Age INTEGER NOT NULL,
    Province TEXT NOT NULL,
    Segment TEXT NOT NULL,
    JoinDate TEXT NOT NULL,
    CreditScore INTEGER NOT NULL
)""")

cur.execute("""
CREATE TABLE Accounts (
    AccountID INTEGER PRIMARY KEY,
    CustomerID INTEGER NOT NULL,
    AccountType TEXT NOT NULL,
    Balance REAL NOT NULL,
    OpenDate TEXT NOT NULL,
    FOREIGN KEY (CustomerID) REFERENCES Customers(CustomerID)
)""")

cur.execute("""
CREATE TABLE Loans (
    LoanID INTEGER PRIMARY KEY,
    CustomerID INTEGER NOT NULL,
    LoanType TEXT NOT NULL,
    LoanAmount REAL NOT NULL,
    InterestRate REAL NOT NULL,
    TermMonths INTEGER NOT NULL,
    Status TEXT NOT NULL,
    IssueDate TEXT NOT NULL,
    FOREIGN KEY (CustomerID) REFERENCES Customers(CustomerID)
)""")

cur.execute("""
CREATE TABLE Transactions (
    TransactionID INTEGER PRIMARY KEY,
    AccountID INTEGER NOT NULL,
    TransactionDate TEXT NOT NULL,
    TransactionType TEXT NOT NULL,
    Amount REAL NOT NULL,
    FOREIGN KEY (AccountID) REFERENCES Accounts(AccountID)
)""")

cur.executemany("INSERT INTO Customers VALUES (:CustomerID,:FirstName,:LastName,:Age,:Province,:Segment,:JoinDate,:CreditScore)", customers)
cur.executemany("INSERT INTO Accounts VALUES (:AccountID,:CustomerID,:AccountType,:Balance,:OpenDate)", accounts)
cur.executemany("INSERT INTO Loans VALUES (:LoanID,:CustomerID,:LoanType,:LoanAmount,:InterestRate,:TermMonths,:Status,:IssueDate)", loans)
cur.executemany("INSERT INTO Transactions VALUES (:TransactionID,:AccountID,:TransactionDate,:TransactionType,:Amount)", transactions)

conn.commit()
conn.close()
print(f"wrote {db_path}")
