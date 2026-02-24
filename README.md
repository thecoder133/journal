# Coding Journal

A personal developer journal built with Flask and SQLite. Log what you learn every day as you code.

## Features

- Create, read, update, and delete journal entries
- Entries are stored in a local SQLite database and persist between sessions

## Setup

1. Clone the repository and navigate to the project folder
2. Create and activate a virtual environment:

   ```bash
   python -m venv venv
   source venv/bin/activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Run the app:

   ```bash
   flask run
   ```

5. Open your browser and go to `http://localhost:5000`

## Usage

- **Homepage** — View all your journal entries
- **New Entry** — Click "New Entry" to log what you learned
- **Edit** — Click "Edit" on any entry to update it
- **Delete** — Click "Delete" on any entry to remove it
