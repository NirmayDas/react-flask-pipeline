% Server (Flask API)

## Prerequisites
- Python 3.10+ (3.13 works)
- Optional: virtualenv for isolated installs

## Setup
- `cd server`
- Create venv (Windows PowerShell): `python -m venv .venv`
- Activate: `.\\.venv\\Scripts\\Activate`
- Install deps: `pip install -r requirements.txt`

## Run
- `python app.py` (serves on `http://localhost:5000`)

## Endpoints (examples)
- Check in: `http://localhost:5000/api/checkin?projectId=P1&qty=5`
- Check out: `http://localhost:5000/api/checkout?projectId=P1&qty=2`
- Join: `http://localhost:5000/api/join?projectId=P1`
- Leave: `http://localhost:5000/api/leave?projectId=P1`

## CORS
- The API allows requests from the React dev server at `http://localhost:3000`.

## Notes
- Deactivate venv: `deactivate`
