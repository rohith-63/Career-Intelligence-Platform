import sqlite3


def get_connection(db_path):
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    return conn


def init_db(db_path):
    conn = get_connection(db_path)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            course TEXT NOT NULL,
            marks REAL NOT NULL,
            attendance REAL NOT NULL,
            status TEXT DEFAULT 'active'
        )
    """)
    conn.commit()
    conn.close()


def list_students(db_path):
    conn = get_connection(db_path)
    rows = conn.execute("SELECT * FROM students ORDER BY id DESC").fetchall()
    conn.close()
    return [dict(r) for r in rows]


def add_student(db_path, name, email, course, marks, attendance):
    conn = get_connection(db_path)
    try:
        conn.execute(
            "INSERT INTO students (name, email, course, marks, attendance) VALUES (?,?,?,?,?)",
            (name, email, course, marks, attendance),
        )
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False
    finally:
        conn.close()


def get_student(db_path, student_id):
    conn = get_connection(db_path)
    row = conn.execute("SELECT * FROM students WHERE id=?", (student_id,)).fetchone()
    conn.close()
    return dict(row) if row else None


def delete_student(db_path, student_id):
    conn = get_connection(db_path)
    conn.execute("DELETE FROM students WHERE id=?", (student_id,))
    conn.commit()
    conn.close()
