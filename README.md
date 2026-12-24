(
echo # QA Automation Portfolio - Playwright, pytest, API & SQLite
echo.
echo Practical QA automation suite built with Python 3.11, `pytest`, `pytest-playwright`, `requests`, and `sqlite3`.
echo.
echo ## What Is Covered
echo - **Manual Test Cases:** `test_cases_login.md`
echo - **UI Smoke & Login Tests:** `test_smoke.py`, `test_login.py` against SauceDemo
echo - **API Tests:** `test_api_posts.py` (`200`, schema validation, `201`, `404`)
echo - **Database Verification:** `test_db_sqlite.py` (fixtures, queries, `UNIQUE` constraint)
echo.
echo ## Setup and Run
echo `cmd
echo python -m venv .venv
echo .venv\Scripts\activate.bat
echo pip install -r requirements.txt
echo playwright install chromium
echo pytest -v
echo `
) > D:\Projects\qa-playwright-python\README.md
