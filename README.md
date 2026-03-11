# Super Advanced Financial Management System (Phase 1–5 Baseline)

This repository now contains:
- Phase 1 foundation
- Phase 2 transaction/reporting baseline
- Phase 3 control-layer baseline modules
- Phase 4 enterprise-layer baseline modules
- Phase 5 intelligence baseline (forecasting + anomaly detection)

## Implemented apps
`core`, `users`, `dashboard`, `companies`, `accounts`, `categories`, `transactions`, `reports`, `budgets`, `approvals`, `notifications`, `pettycash`, `receivables`, `payables`, `audits`, `reconciliations`, `recurring`, `assets`, `liabilities`, `intelligence`

## Quick Start

```bash
cd financial_system
python3 -m venv .venv
source .venv/bin/activate
pip install django
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```

## Current Scope

The project now supports baseline flows across core finance, control modules, enterprise modules, and an initial intelligence layer for forecasts and anomaly flags.
