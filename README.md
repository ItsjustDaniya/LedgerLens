# LedgerLens — milestone 1
Synthetic commerce reconciliation prototype. All monetary values are integer paise (100 paise = INR 1). Run with Python 3.10+.

```sh
pip install -r requirements.txt
python -m pytest -q
python -m uvicorn app:app --reload
```
Open http://127.0.0.1:8000/docs to explore the API. The seeded dataset contains 1,000 orders. The engine detects missing overdue settlements, excess fees and excess refund deductions (simulated duplicate refunds). Excess refund deductions in real data require further evidence before confirming duplication. Multiple settlements are flagged for review, not automatically considered errors. Pending settlements are not confirmed leakage. This is an in-memory prototype, not a production ledger. No external APIs, AI, database, bank matching or authentication yet.
