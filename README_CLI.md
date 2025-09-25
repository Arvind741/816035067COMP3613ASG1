# 🗓️ Staff Rostering App — CLI Reference

This document provides a full reference for the Flask CLI commands used in the Staff Rostering App. It includes setup instructions, command usage, and known test behavior.

---

## 🚀 Project Overview

This app allows administrators to manage staff shifts, clock-in/clock-out times, and generate weekly reports — all via the command line. It supports user creation, shift scheduling, and testing through a structured CLI built with Flask.

---

## 🧭 CLI Commands

### 🧱 Initialization
flask init

Creates and initializes the database
Inserts default users if none exist
------------------------------------------------------------------------------
👤 User Commands
Create a user:
flask user create <username> <password> <role>

Example: flask user create alice alicepass staff

List users:
flask user list
Returns raw SQLAlchemy objects like [<User 1>, <User 2>]


flask user list json
Returns readable JSON with usernames, roles, and IDs

------------------------------------------------------------------------------
🕒 Shift Commands
Create a shift:
flask shift create <user_id> <start_iso> <end_iso>

Example: flask shift create 2 2025-09-25T09:00:00 2025-09-25T17:00:00


List shifts:
flask shift list
flask shift list json

Clock in to a shift:
flask shift clockin <shift_id>

Clock out of a shift:
flask shift clockout <shift_id>

Generate weekly report:
flask shift report <start_iso> <end_iso>

Example: flask shift report 2025-09-24 2025-09-27


🧪 Test Commands
Run user tests:
flask test user unit
flask test user int
flask test user all

------------------------------------------------------------------------------------------------------------------------------------------------------------------------

⚠️ Known Test Behavior
Some unit and integration tests may fail due to intentional design choices:

User.get_json() includes "role" in its output, but tests expect only "id" and "username"

Password hashing uses pbkdf2:sha256, while tests expect deprecated 'sha256'

Integration tests expect user JSON without "role", which is included in actual output

These differences do not affect app functionality and are documented for transparency.

------------------------------------------------------------------------------------------------------------------------------------------------------------------------
🛠️ Setup Instructions
Clone the repository:

git clone https://github.com/<your-username>/<your-repo-name>.git
cd <your-repo-name>
Create and activate a virtual environment:

python -m venv venv
venv\Scripts\activate  
Install dependencies:
pip install -r requirements.txt

Set the Flask app:
$env:FLASK_APP = "wsgi.py"  

Initialize the database:
flask init

------------------------------------------------------------------------------------------------------------------------------------------------------------------------
👨‍💻 Author
Arvind Ramsook 
University of the West Indies 
COMP3613 Software Engineering
Assignment  1 
September 2025