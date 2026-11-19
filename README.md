# Career Venture Lab | PSY-2 Study Habits & Wellness Education Studio

- **Pathway:** `PSY-2` (Psychology / Behavioral Science — Study Habits & Wellness Education Studio)
- **Math Course & Approved Level:** Precalculus (`Advanced`)
- **Disclaimer:** Nonclinical educational simulation only. Fictional business, customers, funding, and transactions.

## Quick Start (Local)
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Render Deployment Command
```bash
streamlit run app.py --server.address 0.0.0.0 --server.port $PORT
```

## Repository Contents
- `app.py` — Complete 8-tab Streamlit simulation dashboard (Inputs & Ledger, Precalculus Foundation/Applied/Advanced Math, AI Department Handoffs, Report Center & Decision Memos, Costed Marketing Studio, Frozen-Snapshot Practice Assessments, Fictional Storefront, and Acceptance Tests).
- `requirements.txt` — Python dependencies for local and Render deployment.
- `sample_data/monthly_fixture.csv` — Official PSY-2 3-month fixture dataset (`2027-01` through `2027-03`).
- `sample_data/baseline_snapshot.json` — Opening baseline JSON snapshot (`SNAP-001`, `state_version=1`).
- `tests/test_psy2_engine.py` — Automated pytest / standalone acceptance tests verifying PSY-2 math, fixture replay, quality separation, and duplicate-run protection.
- `DEPARTMENT_PROMPTS.md` — Copy-ready system instructions for all 4 departmental AI assistants (Finance, Operations, Market and Marketing, Independent Reviewer).