# Hospital Appointment Booking — BeautifulSoup Web Sourcing (Day 9)

## Description
Educational web-sourcing component for a hospital appointment research project. It fetches an allowed public HTML page, extracts structural tables using BeautifulSoup, converts them into pandas DataFrames and exports CSV files. It does not book appointments or collect patient data.

## Features
- BeautifulSoup structural table extraction and CSS selectors.
- pandas DataFrame conversion and CSV export.
- URL, timeout, response-type and missing-table checks.
- HTTP/network error handling.
- Offline fixture-based unit and edge-case tests.
- External settings in config/settings.json.
- GitHub Actions tests on every push and pull request.

## Windows PowerShell setup
```powershell
python -m venv .venv
.venv\\Scripts\\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```
If `python` is not recognized, install Python from https://www.python.org/downloads/windows/, tick **Add Python to PATH**, then reopen VS Code.

## Run scraper
```powershell
python src/portal_tables.py
```
CSV files will be saved in `output/`.

## Run tests
```powershell
python -m unittest discover -s tests -v
```
Tests use a local HTML fixture and do not need internet.

## Measure time
```powershell
Measure-Command { python src/portal_tables.py }
Measure-Command { python -m unittest discover -s tests -v }
Measure-Command { pip install -r requirements.txt }
```
Copy `TotalSeconds` into this table. Timings vary by laptop, network and package cache.

| Task | Measured seconds |
|---|---:|
| Dependency installation | Fill after running |
| Scraper execution | Fill after running |
| Unit tests | Fill after running |

## Design notes
`src/portal_tables.py` contains URL checks, HTTP fetch, BeautifulSoup parsing and CSV export. `config/settings.json` stores target URL, timeout, selector and output folder. `tests/fixtures/` contains offline HTML test data.

## Error handling and edge cases
Rejects blank or invalid URLs, embedded credentials, invalid timeout, empty HTML, missing tables, header-only tables, non-HTML responses, HTTP errors and network failures. Supports multiple tables and CSS selectors.

## Responsible sourcing
Use only public pages you are permitted to access. Respect the portal's terms and robots.txt, request limits and privacy rules. Never bypass logins, CAPTCHAs or access controls, or collect patient-sensitive information.

## GitHub push
```powershell
git init
git add .
git commit -m "Day 9 BeautifulSoup hospital web sourcing"
git branch -M main
git remote add origin YOUR_GITHUB_REPOSITORY_URL
git push -u origin main
```
\n\n## Package-build test timing\n\n- Unit test execution: **12.5239 seconds** (exit code 0). Your laptop timing may differ; measure locally with the commands above. Scraper and installation timings depend on internet and environment.\n