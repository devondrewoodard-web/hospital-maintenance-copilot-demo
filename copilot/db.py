"""Read-only access to the asset register and work order history.

The manager flow lets the model write SQL. Four independent locks keep that safe:
  1. the file is opened read-only,
  2. only one statement, and it must start with SELECT or WITH,
  3. a SQLite authorizer allows reads and nothing else (no ATTACH, no PRAGMA, no writes),
  4. a row cap and a time limit.
"""
from __future__ import annotations

import re
import sqlite3
import time

from . import config


class SqlRejected(ValueError):
    """The query was not run."""


_ALLOWED_ACTIONS = {sqlite3.SQLITE_SELECT, sqlite3.SQLITE_READ, sqlite3.SQLITE_FUNCTION}
if hasattr(sqlite3, "SQLITE_RECURSIVE"):
    _ALLOWED_ACTIONS.add(sqlite3.SQLITE_RECURSIVE)
_TABLES = {"assets", "work_orders", "parts", "technicians"}


def _authorizer(action, arg1, arg2, dbname, source):
    if action not in _ALLOWED_ACTIONS:
        return sqlite3.SQLITE_DENY
    if action == sqlite3.SQLITE_READ and arg1 not in _TABLES:
        return sqlite3.SQLITE_DENY  # blocks sqlite_master and anything else
    return sqlite3.SQLITE_OK


def connect() -> sqlite3.Connection:
    con = sqlite3.connect(f"file:{config.DB_PATH}?mode=ro", uri=True)
    con.row_factory = sqlite3.Row
    return con


def _strip_comments(sql: str) -> str:
    sql = re.sub(r"/\*.*?\*/", " ", sql, flags=re.S)
    return re.sub(r"--[^\n]*", " ", sql)


def validate(sql: str) -> str:
    cleaned = _strip_comments(sql).strip().rstrip(";").strip()
    if not cleaned:
        raise SqlRejected("Empty query.")
    if ";" in cleaned:
        raise SqlRejected("Only one statement is allowed.")
    if not re.match(r"(?is)^(select|with)\b", cleaned):
        raise SqlRejected("Only SELECT queries are allowed. This connection cannot change data.")
    return cleaned


def run_select(sql: str, max_rows: int | None = None) -> dict:
    """Runs one read-only query. Returns columns, rows and whether the row cap cut the result."""
    cleaned = validate(sql)
    max_rows = max_rows or config.SQL_MAX_ROWS
    con = connect()
    deadline = time.monotonic() + config.SQL_TIMEOUT_SECONDS
    con.set_progress_handler(lambda: 1 if time.monotonic() > deadline else 0, 10_000)
    con.set_authorizer(_authorizer)
    try:
        cur = con.execute(cleaned)
        rows = cur.fetchmany(max_rows + 1)
        columns = [d[0] for d in cur.description] if cur.description else []
    except sqlite3.DatabaseError as e:
        msg = str(e)
        if "not authorized" in msg or "prohibited" in msg:
            raise SqlRejected("That query touches something outside the four reporting tables, "
                              "or tries to do more than read.") from e
        if "interrupted" in msg:
            raise SqlRejected(f"The query ran longer than {config.SQL_TIMEOUT_SECONDS:.0f} seconds and was stopped.") from e
        raise SqlRejected(f"SQL error: {msg}") from e
    finally:
        con.close()
    truncated = len(rows) > max_rows
    return {"columns": columns, "rows": [list(r) for r in rows[:max_rows]],
            "row_count": min(len(rows), max_rows), "truncated": truncated, "sql": cleaned}


SCHEMA_FOR_PROMPT = """\
SQLite database. "Now" is 2026-12-05 09:00. History starts 2024-12-01. Dates are text
'YYYY-MM-DD' or 'YYYY-MM-DD HH:MM' and compare correctly as strings.

assets(asset_id, name, short_name, category, model, manufacturer, asset_class, risk_class,
       department, building, floor, room, serial_number, install_date, warranty_end,
       pm_interval_months, last_pm_date, next_pm_due, status, service_by, manual_id, replacement_cost)
  asset_class: clinical | facility.  risk_class: life_support | high | medium.
  status: in_service | out_of_service.  service_by: in_house | vendor.
  short_name is set for plant assets only: CH-1..4, AHU-1..16, EL-1..8, SV-1..6, GEN-1..3, ATS-1..6, BLR-1..3, FP-1.

work_orders(wo_id, asset_id, asset_name, model, department, type, priority, status, problem_code,
            description, reported_by, opened_at, first_response_at, closed_at, cause, action_taken,
            technician_id, labor_hours, parts_used, parts_cost, turnaround_hours, downtime_hours,
            downtime_basis, pm_due_date, pm_on_time, pm_result)
  type: CM (corrective) | PM (planned).  priority: P1 | P2 | P3 (CM), P4 (PM).
  status: closed | in_progress | on_hold_parts | on_hold_vendor | scheduled | overdue.
    A PM is 'overdue' only once its due month has ended. One due earlier this month is still
    'scheduled', so count overdue PMs by status, not by comparing dates.
  downtime_hours = hours the hospital was without the asset's function (CM only). It is 0 when a
    spare covered the failure (downtime_basis 'spare_swapped') or the asset kept running
    ('kept_running'); it runs to "now" for an asset still down ('open_to_date').
  turnaround_hours = opened to closed (closed CM only). Use it for repair speed, not for downtime.
  pm_on_time: 'Y' | 'N' (closed PM only).  pm_result: pass | fail.
  parts_used: part numbers separated by ';'.

parts(part_number, description, model, unit_cost, on_hand, reorder_point, stocked_at)
technicians(technician_id, name, role, team)

Joins: work_orders.asset_id = assets.asset_id; work_orders.technician_id = technicians.technician_id.
Labor rate for cost questions: 85 US dollars an hour.
"""
