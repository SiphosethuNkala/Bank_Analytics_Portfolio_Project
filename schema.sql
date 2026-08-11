-- ============================================================
-- Bank Customer & Loan Analytics — Database Schema
-- Portfolio project by Siphosethu Nomthandazo Nkala
-- ============================================================

CREATE TABLE Customers (
    CustomerID   INTEGER PRIMARY KEY,
    FirstName    TEXT NOT NULL,
    LastName     TEXT NOT NULL,
    Age          INTEGER NOT NULL,
    Province     TEXT NOT NULL,
    Segment      TEXT NOT NULL,        -- Retail | Private Banking | Business Banking | Student
    JoinDate     TEXT NOT NULL,
    CreditScore  INTEGER NOT NULL
);

CREATE TABLE Accounts (
    AccountID    INTEGER PRIMARY KEY,
    CustomerID   INTEGER NOT NULL,
    AccountType  TEXT NOT NULL,        -- Cheque | Savings | Credit Card | Business Current
    Balance      REAL NOT NULL,
    OpenDate     TEXT NOT NULL,
    FOREIGN KEY (CustomerID) REFERENCES Customers(CustomerID)
);

CREATE TABLE Loans (
    LoanID       INTEGER PRIMARY KEY,
    CustomerID   INTEGER NOT NULL,
    LoanType     TEXT NOT NULL,        -- Personal Loan | Vehicle Finance | Home Loan | Student Loan
    LoanAmount   REAL NOT NULL,
    InterestRate REAL NOT NULL,
    TermMonths   INTEGER NOT NULL,
    Status       TEXT NOT NULL,        -- Active | Paid Up | Default | Written Off
    IssueDate    TEXT NOT NULL,
    FOREIGN KEY (CustomerID) REFERENCES Customers(CustomerID)
);

CREATE TABLE Transactions (
    TransactionID   INTEGER PRIMARY KEY,
    AccountID       INTEGER NOT NULL,
    TransactionDate TEXT NOT NULL,
    TransactionType TEXT NOT NULL,     -- Deposit | Withdrawal | Debit Order | POS Purchase | ATM Withdrawal | Online Transfer
    Amount          REAL NOT NULL,
    FOREIGN KEY (AccountID) REFERENCES Accounts(AccountID)
);

CREATE INDEX idx_accounts_customer ON Accounts(CustomerID);
CREATE INDEX idx_loans_customer ON Loans(CustomerID);
CREATE INDEX idx_transactions_account ON Transactions(AccountID);
