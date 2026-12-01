# Watchlist Tracker

A small command-line tool to keep track of movies and personal watch ratings in a SQLite database.

## Setup

1. Create and activate a virtual environment:
   `python3 -m venv .venv && source .venv/bin/activate`
2. Install dependencies:
   `pip install -r requirements.txt`
3. Create your local settings file from the example:
   `cp settings.example.json settings.json`

## Database

The SQLite database file (`watchlist.db`) is created automatically in the project root folder on the first run.

## Run

Start the application with:
`python main.py`
