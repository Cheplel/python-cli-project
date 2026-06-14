# PYTHON-CLI_project

Simple project management CLI. This README explains how to set up a Python virtual environment, install required packages, and run the CLI.

## Setup (Windows PowerShell)

1. Create a virtual environment (optional if you already have one):

```powershell
python -m venv .venv
```

2. Activate the virtual environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

3. Install dependencies from `requirements.txt`:

```powershell
pip install -r requirements.txt
```

If you use an existing venv (example from this workspace):

```powershell
& C:/Users/Dell/.virtualenvs/python-oop1-bookstore-v_UNSdKz/Scripts/python.exe -m pip install -r requirements.txt
```

4. (Optional) Freeze installed packages for reproducibility:

```powershell
pip freeze > requirements.txt
```

## Run

From the project root run:

```powershell
python main.py
```

Or with the workspace venv:

```powershell
& C:/Users/Dell/.virtualenvs/python-oop1-bookstore-v_UNSdKz/Scripts/python.exe c:/Users/Dell/Desktop/PYTHON-CLI_project/main.py
```

## Recommended packages

- `rich` — nicer CLI output (tables, colors)
- `python-dateutil` — robust date parsing and formatting
- `email-validator` — reliable email validation

## Next steps

- Implement helper functions in `utils/helpers.py` to use these libraries (I can implement the first four helpers next).
