from App.models import Shift, User
from App.database import db
from datetime import datetime, date, timedelta

def create_shift(user_id, start_time, end_time):
    """Create and persist a shift for user_id."""
    # Optionally validate user exists
    user = db.session.get(User, user_id)
    if not user:
        raise ValueError("User not found")
    shift = Shift(user_id=user_id, start_time=start_time, end_time=end_time)
    db.session.add(shift)
    db.session.commit()
    return shift

def get_shift(shift_id):
    return db.session.get(Shift, shift_id)

def get_all_shifts():
    return db.session.scalars(db.select(Shift).order_by(Shift.start_time)).all()

def get_all_shifts_json():
    shifts = get_all_shifts()
    if not shifts:
        return []
    return [s.get_json() for s in shifts]

def get_shifts_for_user(user_id):
    result = db.session.execute(db.select(Shift).filter_by(user_id=user_id).order_by(Shift.start_time))
    return result.scalars().all()

def clock_in(shift_id, ts=None):
    shift = get_shift(shift_id)
    if not shift:
        return None
    shift.clock_in_shift(ts)
    db.session.commit()
    return shift

def clock_out(shift_id, ts=None):
    shift = get_shift(shift_id)
    if not shift:
        return None
    shift.clock_out_shift(ts)
    db.session.commit()
    return shift

def get_shifts_between(start_date, end_date):
    """Return shifts whose start_time date is between start_date and end_date (inclusive)."""
    # Normalize to datetimes if dates passed
    start_dt = datetime.combine(start_date, datetime.min.time()) if isinstance(start_date, date) else start_date
    end_dt = datetime.combine(end_date, datetime.max.time()) if isinstance(end_date, date) else end_date
    result = db.session.execute(db.select(Shift).filter(Shift.start_time >= start_dt, Shift.start_time <= end_dt).order_by(Shift.start_time))
    return result.scalars().all()

def weekly_report(start_date, end_date):
    """Return report rows for shifts in range for admin use."""
    shifts = get_shifts_between(start_date, end_date)
    report = []
    for s in shifts:
        user = db.session.get(User, s.user_id)
        duration = None
        if s.clock_in and s.clock_out:
            duration = s.clock_out - s.clock_in
        report.append({
            "shift_id": s.id,
            "user": user.get_json() if user else {"id": s.user_id},
            "start_time": s.start_time,
            "end_time": s.end_time,
            "clock_in": s.clock_in,
            "clock_out": s.clock_out,
            "duration": duration
        })
    return report
