# Library Record Manager

A clean, dual-interface **Library Record Manager** built by **Hitesh Kharkwal** (`A26MCAAIG0007`) featuring both an interactive browser-based web dashboard and a persistent Python command-line application.

## Project Structure

- `index.html` — Semantic HTML5 interface with live summary cards, form validation, search, and status filtering.
- `style.css` — Responsive dashboard styling with status badges, focus states, and mobile layout support.
- `script.js` — Client-side state management backed by `localStorage`, duplicate ID validation, live filtering, and one-click sample data loading.
- `library_manager.py` — Terminal-based CLI manager with automatic JSON persistence (`library_books.json`), formatted tabular output, duplicate ID checks, and partial-match search.

## Features

- **Add & Validate Books:** Prevents empty inputs and duplicate Book IDs (case-insensitive).
- **Live Search & Status Filtering:** Search across Book ID, Book Name, and Author, and filter by `All`, `Available`, or `Issued`.
- **Issue & Return Workflow:** Toggle availability status with instant feedback and updated summary counters.
- **Persistent Storage:** Automatically saves records in `localStorage` (Web UI) and `library_books.json` (Python CLI).
- **Quick Demo Mode:** Click **Load Sample Books** in the web interface to populate sample records immediately during presentations.
