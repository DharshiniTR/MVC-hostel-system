# Hostel Outpass System

A console-based Python project that uses the MVC pattern.

## Features
- Warden: add students, view students, approve outpass
- Student: request outpass, check status
- Outpasses of up to 2 days can be approved
- A second request is blocked while one is pending or accepted

## Project structure
- `model.py`: Student and Outpass data
- `view.py`: input and output
- `controller.py`: rules
- `main.py`: menu

## How to run
```
python main.py
```

## Note
Data is kept in memory, so it is lost when the program closes.

## Future improvements
- Database
- Warden login
- Mark return
