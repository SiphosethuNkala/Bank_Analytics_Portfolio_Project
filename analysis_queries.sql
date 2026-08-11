-- ============================================================
-- Bank Customer & Loan Analytics — Business Analysis Queries
-- Portfolio project by Siphosethu Nomthandazo Nkala
-- Each query answers a real business question a Business
-- Analyst or BI Analyst would be asked to investigate.
-- ============================================================

-- 1. Customer segmentation: how many customers per segment, and
--    their average credit score (informs targeted product offers)
SELECT
    Segment,
    COUNT(*)                       AS CustomerCount,
    ROUND(AVG(CreditScore), 0)     AS AvgCreditScore
FROM Customers
GROUP BY Segment
ORDER BY CustomerCount DESC;


-- 2. Loan default rate by loan type (a core risk-reporting metric)
SELECT
    LoanType,
    COUNT(*)                                            AS TotalLoans,
    SUM(CASE WHEN Status = 'Default' THEN 1 ELSE 0 END) AS DefaultedLoans,
    ROUND(100.0 * SUM(CASE WHEN Status = 'Default' THEN 1 ELSE 0 END) / COUNT(*), 1) AS DefaultRatePct
FROM Loans
GROUP BY LoanType
ORDER BY DefaultRatePct DESC;


-- 3. Loan default rate by province (identifies geographic risk concentration)
SELECT
    c.Province,
    COUNT(l.LoanID)                                            AS TotalLoans,
    SUM(CASE WHEN l.Status = 'Default' THEN 1 ELSE 0 END)      AS DefaultedLoans,
    ROUND(100.0 * SUM(CASE WHEN l.Status = 'Default' THEN 1 ELSE 0 END) / COUNT(l.LoanID), 1) AS DefaultRatePct
FROM Loans l
JOIN Customers c ON c.CustomerID = l.CustomerID
GROUP BY c.Province
ORDER BY DefaultRatePct DESC;


-- 4. Top 10 customers by total account balance (relationship managers'
--    priority list for private banking upsell)
SELECT
    c.CustomerID,
    c.FirstName || ' ' || c.LastName AS CustomerName,
    c.Segment,
    ROUND(SUM(a.Balance), 2)          AS TotalBalance
FROM Customers c
JOIN Accounts a ON a.CustomerID = c.CustomerID
GROUP BY c.CustomerID
ORDER BY TotalBalance DESC
LIMIT 10;


-- 5. Monthly transaction volume and value trend (for the BI dashboard's
--    trend line — spending/activity pattern over time)
SELECT
    strftime('%Y-%m', TransactionDate) AS Month,
    COUNT(*)                            AS TransactionCount,
    ROUND(SUM(Amount), 2)               AS NetAmount
FROM Transactions
GROUP BY Month
ORDER BY Month;


-- 6. Accounts with a negative balance (early-warning / financial distress list)
SELECT
    a.AccountID,
    c.FirstName || ' ' || c.LastName AS CustomerName,
    a.AccountType,
    a.Balance
FROM Accounts a
JOIN Customers c ON c.CustomerID = a.CustomerID
WHERE a.Balance < 0
ORDER BY a.Balance ASC;


-- 7. Average loan amount and interest rate by credit score band
--    (supports pricing/risk policy review)
SELECT
    CASE
        WHEN c.CreditScore < 580 THEN 'Poor (<580)'
        WHEN c.CreditScore < 670 THEN 'Fair (580-669)'
        WHEN c.CreditScore < 740 THEN 'Good (670-739)'
        WHEN c.CreditScore < 800 THEN 'Very Good (740-799)'
        ELSE 'Excellent (800+)'
    END                                AS CreditScoreBand,
    COUNT(l.LoanID)                    AS LoanCount,
    ROUND(AVG(l.LoanAmount), 2)        AS AvgLoanAmount,
    ROUND(AVG(l.InterestRate), 2)      AS AvgInterestRate
FROM Loans l
JOIN Customers c ON c.CustomerID = l.CustomerID
GROUP BY CreditScoreBand
ORDER BY AvgInterestRate DESC;


-- 8. Customer tenure vs product holding (do longer-tenured customers
--    hold more products? — cross-sell insight)
SELECT
    c.CustomerID,
    c.JoinDate,
    CAST((julianday('2026-08-05') - julianday(c.JoinDate)) / 365 AS INTEGER) AS TenureYears,
    COUNT(DISTINCT a.AccountID) AS NumAccounts,
    COUNT(DISTINCT l.LoanID)    AS NumLoans
FROM Customers c
LEFT JOIN Accounts a ON a.CustomerID = c.CustomerID
LEFT JOIN Loans l ON l.CustomerID = c.CustomerID
GROUP BY c.CustomerID
ORDER BY TenureYears DESC
LIMIT 15;


-- 9. Transaction type mix (what proportion of activity is digital vs
--    branch/ATM — informs channel strategy)
SELECT
    TransactionType,
    COUNT(*)                                          AS TransactionCount,
    ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM Transactions), 1) AS PctOfTotal
FROM Transactions
GROUP BY TransactionType
ORDER BY TransactionCount DESC;


-- 10. Written-off loan exposure (total Rand value at risk — a headline
--     figure for a credit risk report)
SELECT
    LoanType,
    COUNT(*)                    AS WrittenOffCount,
    ROUND(SUM(LoanAmount), 2)   AS TotalExposure
FROM Loans
WHERE Status = 'Written Off'
GROUP BY LoanType
ORDER BY TotalExposure DESC;
