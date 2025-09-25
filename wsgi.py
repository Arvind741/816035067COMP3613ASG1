import click, pytest, sys
from flask.cli import AppGroup, with_appcontext
from App.database import db, get_migrate
from App.main import create_app

# Import controllers
from App.controllers import (
    create_user,
    get_all_users_json,
    get_all_users,
    initialize
)

# Import shift-specific functions
from App.controllers.shift import (
    create_shift,
    get_all_shifts,
    get_all_shifts_json,
    clock_in,
    clock_out,
    weekly_report
)

from datetime import datetime

app = create_app()
migrate = get_migrate(app)

'''
Database / Initialization Commands
'''
@app.cli.command("init")
def init():
    result = initialize()
    print("database initialized:", result)

'''
User Commands (group)
'''
user_cli = AppGroup('user', help='User object commands')

@user_cli.command("create")
@click.argument("username", default="rob")
@click.argument("password", default="robpass")
@click.argument("role", default="staff")
def create_user_command(username, password, role):
    create_user(username, password, role)
    print(f'{username} ({role}) created!')

@user_cli.command("list")
@click.argument("format", default="string")
def list_user_command(format):
    if format == 'string':
        print(get_all_users())
    else:
        print(get_all_users_json())

app.cli.add_command(user_cli)

'''
Shift Commands (group)
'''
shift_cli = AppGroup('shift', help='Shift object commands')

@shift_cli.command("create")
@click.argument("user_id", type=int)
@click.argument("start_iso")
@click.argument("end_iso")
def create_shift_command(user_id, start_iso, end_iso):
    start_time = datetime.fromisoformat(start_iso)
    end_time = datetime.fromisoformat(end_iso)
    shift = create_shift(user_id, start_time, end_time)
    print("Shift created:", shift.get_json())

@shift_cli.command("list")
@click.argument("format", default="string")
def list_shift_command(format):
    if format == 'string':
        print(get_all_shifts())
    else:
        print(get_all_shifts_json())

@shift_cli.command("clockin")
@click.argument("shift_id", type=int)
def clockin_command(shift_id):
    shift = clock_in(shift_id)
    if shift:
        print("Clocked in:", shift.get_json())
    else:
        print("Shift not found")

@shift_cli.command("clockout")
@click.argument("shift_id", type=int)
def clockout_command(shift_id):
    shift = clock_out(shift_id)
    if shift:
        print("Clocked out:", shift.get_json())
    else:
        print("Shift not found")

@shift_cli.command("report")
@click.argument("start_iso")
@click.argument("end_iso")
def report_command(start_iso, end_iso):
    try:
        start_dt = datetime.fromisoformat(start_iso)
    except Exception:
        start_dt = datetime.fromisoformat(start_iso + "T00:00:00")
    try:
        end_dt = datetime.fromisoformat(end_iso)
    except Exception:
        end_dt = datetime.fromisoformat(end_iso + "T23:59:59")
    rpt = weekly_report(start_dt.date(), end_dt.date())
    if not rpt:
        print("No records")
        return
    for row in rpt:
        print(f"Shift {row['shift_id']} user={row['user']} start={row['start_time']} end={row['end_time']} in={row['clock_in']} out={row['clock_out']} duration={row['duration']}")

app.cli.add_command(shift_cli)

'''
Test Commands
'''
test = AppGroup('test', help='Testing commands')

@test.command("user")
@click.argument("type", default="all")
def user_tests_command(type):
    if type == "unit":
        sys.exit(pytest.main(["-k", "UserUnitTests"]))
    elif type == "int":
        sys.exit(pytest.main(["-k", "UserIntegrationTests"]))
    else:
        sys.exit(pytest.main(["-k", "App"]))

app.cli.add_command(test)
