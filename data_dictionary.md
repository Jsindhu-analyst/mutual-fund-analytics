# Mutual Fund Analytics - Data Dictionary

## Table: fact_nav

| Column | Data Type | Description |
|----------|----------|----------|
| amfi_code | INTEGER | Unique AMFI scheme code |
| date | DATE | NAV date |
| nav | REAL | Net Asset Value |

---

## Table: fact_transactions

| Column | Data Type | Description |
|----------|----------|----------|
| investor_id | INTEGER | Unique investor ID |
| transaction_type | TEXT | SIP, Lumpsum, Redemption |
| amount | REAL | Transaction amount |
| state | TEXT | Investor state |
| payment_mode | TEXT | UPI, Net Banking, Cheque, Mandate |
| kyc_status | TEXT | Investor KYC status |

---

## Table: fact_performance

| Column | Data Type | Description |
|----------|----------|----------|
| amfi_code | INTEGER | Unique AMFI scheme code |
| scheme_name | TEXT | Mutual fund scheme name |
| return_1yr_pct | REAL | 1 Year Return (%) |
| return_3yr_pct | REAL | 3 Year Return (%) |
| return_5yr_pct | REAL | 5 Year Return (%) |
| expense_ratio_pct | REAL | Expense Ratio (%) |
| aum_crore | REAL | Assets Under Management (Crores) |