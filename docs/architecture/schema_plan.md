# Schema Plan

## Implemented models
- `users.Role`
- `users.User` (custom user model)
- `companies.Company`
- `companies.Branch`
- `accounts.Account`
- `categories.Category`
- `transactions.Transaction`
- `transactions.TransactionAttachment`
- `budgets.Budget`
- `budgets.BudgetLine`
- `approvals.ApprovalRequest`
- `notifications.Notification`
- `pettycash.PettyCashRequest`
- `receivables.Receivable`
- `payables.Payable`
- `audits.AuditLog`
- `reconciliations.Reconciliation`
- `recurring.RecurringTransaction`
- `assets.Asset`
- `liabilities.Liability`
- `intelligence.ForecastSnapshot`
- `intelligence.AnomalyAlert`

## Design choices
- Use `TextChoices` for controlled enums.
- Keep income/expense in unified `Transaction.transaction_type`.
- Tie approvals directly to transactions.
- Keep phased models minimal while preserving extensibility for workflow depth.
- Keep intelligence logic in service functions to support future scheduled jobs.

## Planned model expansion
- `ApprovalStep`
- `ReceivablePayment`
- `PayablePayment`
- `FinancialPeriod`
