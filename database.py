import sqlite3

def run(sql, values=()):
    conn = sqlite3.connect("students.db")
    rows = conn.execute(sql, values).fetchall()
    conn.commit()
    conn.close()
    return rows


run("""
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        age INTEGER NOT NULL CHECK (age > 0 AND age < 120),
        course TEXT NOT NULL,
        is_active INTEGER NOT NULL DEFAULT 1 CHECK (is_active IN (0,1))
    )    
""")

# this will be used to insert rows in the students table
def insert(student):
    rows = run(
        "INSERT INTO students (name, age, course, is_active) VALUES (?, ?, ?, ?) RETURNING id",
        (student["name"], student["age"], student["course"], student["is_active"])
    )
    return rows[0][0]

# This function will be used for getting the students details
def read(student_id=None):
    if student_id is None:
        rows = run("SELECT * FROM students ORDER BY id")
    else:
        rows = run("SELECT * FROM students WHERE id = ?", (student_id,))
        
    students = []
    for row in rows:
        students.append(
            {
                "id": row[0],
                "name": row[1],
                "age": row[2],
                "course": row[3],
                "is_active": row[4]
            }
        )
    return students
    
def update(student_id, student):
    run(
        "UPDATE students SET name = ?, age = ?, course = ?, is_active = ? WHERE id = ?",
        (student["name"], student["age"], student["course"], student["is_active"], student_id)
    )

def delete(student_id):
    run("DELETE FROM students WHERE id = ?", (student_id,))