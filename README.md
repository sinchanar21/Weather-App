# Weather App (Tkinter)

Simple desktop weather app using OpenWeatherMap API and Tkinter.

Requirements
- Python 3.8+
- Packages listed in `requirements.txt`

Setup
1. Create a virtual environment and activate it.
2. Install requirements:

```powershell
python -m venv .venv; .\.venv\Scripts\Activate.ps1; pip install -r requirements.txt
```

3. Replace the API key in `config.py` with your OpenWeatherMap API key.

Environment variable (recommended)
- Instead of editing `config.py`, set an environment variable named `OPENWEATHER_API_KEY`.
- You can copy `.env.example` to `.env` and set the value there for local development.

Example (.env):

```
OPENWEATHER_API_KEY=your_openweather_api_key_here
```

If using PowerShell you can set it for the current session before running:

```powershell
$env:OPENWEATHER_API_KEY = 'your_openweather_api_key_here'
python main.py
```

Run

```powershell
python main.py
```

Notes & next steps
- Consider moving `API_KEY` to an environment variable for security.
- Add forecast support, unit selection (°C/°F), and automatic geolocation.

Security
- Don't commit `.env` to Git — `.gitignore` includes it already.
- If you accidentally committed an API key, rotate it immediately in your OpenWeatherMap account.

Removing a committed key from history (brief):

1) Use the BFG Repo-Cleaner (recommended):
	- Install BFG: https://rtyley.github.io/bfg-repo-cleaner/
	- Make a fresh clone of your repo: `git clone --mirror <repo> repo.git`
	- Run: `bfg --delete-files .env repo.git`
	- Cleanup and push: `cd repo.git; git reflog expire --expire=now --all; git gc --prune=now --aggressive; git push --force`

2) Or use `git filter-branch` (more advanced). Both approaches rewrite history — coordinate with teammates before force-pushing.

