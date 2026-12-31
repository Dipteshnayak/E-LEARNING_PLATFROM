import sqlite3

conn = sqlite3.connect('db.sqlite3')
cur  = conn.cursor()

# ── All tables + row counts ──────────────────────────────────
cur.execute("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name")
tables = [t[0] for t in cur.fetchall()]

print("=" * 55)
print("  DATABASE: db.sqlite3")
print("=" * 55)
print(f"\n{'TABLE NAME':<45} {'ROWS':>6}")
print("-" * 55)
for t in tables:
    cur.execute(f'SELECT COUNT(*) FROM "{t}"')
    count = cur.fetchone()[0]
    print(f"  {t:<43} {count:>6}")

# ── Users table ──────────────────────────────────────────────
print("\n\n=== USERS TABLE ===")
cur.execute("""
    SELECT id, username, email, first_name, last_name, role,
           CASE WHEN firebase_uid IS NOT NULL THEN 'Google' ELSE 'Password' END as auth,
           date_joined
    FROM users ORDER BY date_joined
""")
rows = cur.fetchall()
for r in rows:
    print(f"  ID:{r[0]}  {r[1]:<20} {r[2]:<35} role={r[5]}  auth={r[6]}")

# ── Courses table ─────────────────────────────────────────────
print("\n\n=== COURSES TABLE ===")
cur.execute('SELECT id, title, status, level FROM courses ORDER BY id')
for r in cur.fetchall():
    print(f"  ID:{r[0]}  {r[1]:<50} status={r[2]}  level={r[3]}")

# ── Enrollments ───────────────────────────────────────────────
print("\n\n=== ENROLLMENTS TABLE ===")
cur.execute("""
    SELECT e.id, u.username, c.title, e.enrolled_at
    FROM enrollments e
    JOIN users u ON u.id = e.student_id
    JOIN courses c ON c.id = e.course_id
    ORDER BY e.enrolled_at
""")
rows = cur.fetchall()
if rows:
    for r in rows:
        print(f"  #{r[0]}  {r[1]:<20} enrolled in: {r[2][:40]}")
else:
    print("  (no enrollments yet)")

# ── Quiz Attempts ─────────────────────────────────────────────
print("\n\n=== QUIZ ATTEMPTS ===")
cur.execute("""
    SELECT qa.id, u.username, q.title, qa.score
    FROM quiz_attempts qa
    JOIN users u ON u.id = qa.student_id
    JOIN quizzes q ON q.id = qa.quiz_id
""")
rows = cur.fetchall()
if rows:
    for r in rows:
        print(f"  #{r[0]}  {r[1]:<20} quiz={r[2]:<30} score={r[3]}")
else:
    print("  (no quiz attempts yet)")

conn.close()
print("\n" + "=" * 55)
