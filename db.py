"""SQLite database setup for the Lost & Found Portal (no MySQL needed)."""

from __future__ import annotations

import os
import sqlite3

from werkzeug.security import generate_password_hash  # type: ignore

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "lost_and_found.db")
SCHEMA_PATH = os.path.join(BASE_DIR, "schema_sqlite.sql")

DEFAULT_CATEGORIES = [
    "Bags & Backpacks",
    "Wallets & IDs",
    "Phones & Gadgets",
    "Keys",
    "Clothing & Accessories",
    "Books & School Supplies",
    "Water Bottles & Lunch Boxes",
    "Documents",
    "Other",
]

DEFAULT_LOCATIONS = [
    "Main Gate / Security",
    "Lobby / Reception",
    "Library",
    "Cafeteria",
    "Gym / Sports Area",
    "Classroom Building",
    "Laboratory",
    "Restroom",
    "Parking Area",
    "Hallway / Corridor",
    "Other (specify)",
]

DEFAULT_SETTINGS = [
    ("website_name", "Lost and Found Management System"),
    ("website_logo", ""),
    ("contact_information", ""),
    ("report_guidelines", ""),
    ("max_upload_mb", "3"),
    ("retention_days", "180"),
]

DEMO_USERS = [
    {
        "student_no": "2024-00123",
        "full_name": "Maria Santos",
        "role": "student",
        "password": "student123",
        "program": "BS Computer Science",
    },
    {
        "student_no": "2024-00456",
        "full_name": "Jose Reyes",
        "role": "student",
        "password": "student456",
        "program": "BS Business Administration",
    },
    {
        "student_no": "2024-00246",
        "full_name": "Chritian Peralta",
        "role": "student",
        "password": "student246",
        "program": "BS Information Technology",
    },
    {
        "student_no": "admin",
        "full_name": "Admin",
        "role": "admin",
        "password": "admin123",
        "program": "Lost and Found Office",
    },
]

# Approved demo testimonials. Each entry also creates its own returned claim so
# the public reviews remain consistent with the one-review-per-claim rule.
DEMO_REVIEW_ITEMS = [
    {
        "item": "Blue Backpack",
        "category": "Bags & Backpacks",
        "location": "Library",
        "student_no": "2024-00123",
        "show_name": True,
        "rating": 5,
        "feedback": "I left my backpack on a library table and panicked when I returned. The office matched my description quickly and had it ready the same afternoon.",
        "submitted_at": "2026-02-03 09:24:00",
    },
    {
        "item": "Student ID Wallet",
        "category": "Wallets & IDs",
        "location": "Cafeteria",
        "student_no": "2024-00456",
        "show_name": True,
        "rating": 5,
        "feedback": "My wallet was returned with everything still inside. The staff were patient while I explained what was in it and never made me feel rushed.",
        "submitted_at": "2026-02-07 14:10:00",
    },
    {
        "item": "Black Smartphone",
        "category": "Phones & Gadgets",
        "location": "Gym / Sports Area",
        "student_no": "2024-00246",
        "show_name": True,
        "rating": 4,
        "feedback": "The claim process took a little verification, but the updates were clear the whole time. I got my phone back two days later.",
        "submitted_at": "2026-02-11 11:05:00",
    },
    {
        "item": "Set of House Keys",
        "category": "Keys",
        "location": "Main Gate / Security",
        "student_no": "2024-00123",
        "show_name": False,
        "rating": 5,
        "feedback": "Security found my keys and logged them right away. Getting them back before I had to call my roommate was such a relief.",
        "submitted_at": "2026-02-16 16:42:00",
    },
    {
        "item": "Grey Hoodie",
        "category": "Clothing & Accessories",
        "location": "Lobby / Reception",
        "student_no": "2024-00456",
        "show_name": True,
        "rating": 3,
        "feedback": "It took a few days for the item to appear in the system, but once it did the handover was smooth and friendly.",
        "submitted_at": "2026-02-21 10:18:00",
    },
    {
        "item": "Chemistry Textbook",
        "category": "Books & School Supplies",
        "location": "Library",
        "student_no": "2024-00246",
        "show_name": True,
        "rating": 5,
        "feedback": "I needed this book for an exam and the team understood how urgent it was. They verified ownership and released it the same day.",
        "submitted_at": "2026-02-25 08:55:00",
    },
    {
        "item": "Stainless Water Bottle",
        "category": "Water Bottles & Lunch Boxes",
        "location": "Cafeteria",
        "student_no": "2024-00123",
        "show_name": False,
        "rating": 4,
        "feedback": "A simple item, but I really appreciated how carefully it was catalogued. The whole claim took less than a week.",
        "submitted_at": "2026-03-02 13:31:00",
    },
    {
        "item": "Lab Notebook",
        "category": "Books & School Supplies",
        "location": "Laboratory",
        "student_no": "2024-00456",
        "show_name": True,
        "rating": 5,
        "feedback": "My notes meant a lot and I was nervous about losing them. The office checked the details I gave and returned the notebook intact.",
        "submitted_at": "2026-03-06 15:12:00",
    },
    {
        "item": "Passport Holder",
        "category": "Documents",
        "location": "Main Gate / Security",
        "student_no": "2024-00246",
        "show_name": False,
        "rating": 5,
        "feedback": "I was stressing about travel documents. Security contacted me quickly and walked me through collection with no confusion.",
        "submitted_at": "2026-03-11 09:47:00",
    },
    {
        "item": "Wireless Earbuds",
        "category": "Phones & Gadgets",
        "location": "Gym / Sports Area",
        "student_no": "2024-00123",
        "show_name": True,
        "rating": 4,
        "feedback": "The online form was easy to use and I could track the claim status without emailing anyone. Pickup was quick once approved.",
        "submitted_at": "2026-03-16 17:03:00",
    },
    {
        "item": "Foldable Umbrella",
        "category": "Other",
        "location": "Lobby / Reception",
        "student_no": "2024-00456",
        "show_name": True,
        "rating": 5,
        "feedback": "It rained for two days before I realised my umbrella was missing. The reception team had kept it safe and handed it back with a smile.",
        "submitted_at": "2026-03-22 12:26:00",
    },
    {
        "item": "Scientific Calculator",
        "category": "Books & School Supplies",
        "location": "Classroom Building",
        "student_no": "2024-00246",
        "show_name": True,
        "rating": 2,
        "feedback": "I had to visit twice because the first status update was slow, but the staff eventually found my calculator and returned it.",
        "submitted_at": "2026-03-28 10:40:00",
    },
    {
        "item": "Lunch Box",
        "category": "Water Bottles & Lunch Boxes",
        "location": "Cafeteria",
        "student_no": "2024-00123",
        "show_name": False,
        "rating": 5,
        "feedback": "The cafeteria staff handed it in straight away and the Lost and Found team made the collection simple. Very grateful.",
        "submitted_at": "2026-04-03 12:15:00",
    },
    {
        "item": "Class Ring",
        "category": "Clothing & Accessories",
        "location": "Hallway / Corridor",
        "student_no": "2024-00456",
        "show_name": True,
        "rating": 4,
        "feedback": "This ring has sentimental value, so I was relieved it was recovered. The verification questions were thorough but fair.",
        "submitted_at": "2026-04-09 14:58:00",
    },
    {
        "item": "USB Flash Drive",
        "category": "Other",
        "location": "Library",
        "student_no": "2024-00246",
        "show_name": True,
        "rating": 5,
        "feedback": "I assumed the drive was gone forever. It was logged, matched to my description, and returned the next morning.",
        "submitted_at": "2026-04-14 09:36:00",
    },
]


def connect() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def seed_demo_users(conn: sqlite3.Connection) -> None:
    for user in DEMO_USERS:
        conn.execute(
            "INSERT INTO users (student_no, full_name, role, password_hash, program)"
            " VALUES (?, ?, ?, ?, ?)",
            (
                user["student_no"],
                user["full_name"],
                user["role"],
                generate_password_hash(user["password"]),
                user["program"],
            ),
        )


def _table_columns(conn: sqlite3.Connection, table: str) -> set[str]:
    return {row[1] for row in conn.execute(f"PRAGMA table_info({table})").fetchall()}


def _ensure_columns(conn: sqlite3.Connection) -> None:
    """Best-effort column migrations for older database files."""
    user_columns = {
        "contact_info": "TEXT DEFAULT NULL",
        "avatar_path": "TEXT DEFAULT NULL",
        "notify_matches": "INTEGER NOT NULL DEFAULT 1",
        "notify_updates": "INTEGER NOT NULL DEFAULT 1",
        "is_active": "INTEGER NOT NULL DEFAULT 1",
    }
    existing_users = _table_columns(conn, "users")
    for col, decl in user_columns.items():
        if col not in existing_users:
            conn.execute(f"ALTER TABLE users ADD COLUMN {col} {decl}")

    report_columns = {
        "moderation_status": "TEXT NOT NULL DEFAULT 'approved'",
        "custody_location": "TEXT DEFAULT NULL",
        "claim_state": "TEXT NOT NULL DEFAULT 'available'",
    }
    existing_reports = _table_columns(conn, "reports")
    for col, decl in report_columns.items():
        if col not in existing_reports:
            conn.execute(f"ALTER TABLE reports ADD COLUMN {col} {decl}")

    notification_columns = _table_columns(conn, "notifications")
    if "claim_id" not in notification_columns:
        conn.execute(
            "ALTER TABLE notifications ADD COLUMN claim_id INTEGER DEFAULT NULL"
            " REFERENCES claims(id) ON DELETE SET NULL"
        )


def _seed_lookup_tables(conn: sqlite3.Connection) -> None:
    count = conn.execute("SELECT COUNT(*) FROM categories").fetchone()[0]
    if count == 0:
        conn.executemany(
            "INSERT OR IGNORE INTO categories (name) VALUES (?)",
            [(name,) for name in DEFAULT_CATEGORIES],
        )
    count = conn.execute("SELECT COUNT(*) FROM locations").fetchone()[0]
    if count == 0:
        conn.executemany(
            "INSERT OR IGNORE INTO locations (name) VALUES (?)",
            [(name,) for name in DEFAULT_LOCATIONS],
        )
    conn.executemany(
        "INSERT OR IGNORE INTO app_settings (key, value) VALUES (?, ?)",
        DEFAULT_SETTINGS,
    )


def seed_demo_reviews(conn: sqlite3.Connection) -> None:
    """Seed approved demo testimonials with matching returned claims once."""
    if conn.execute(
        "SELECT 1 FROM app_settings WHERE key = 'demo_reviews_seeded' LIMIT 1"
    ).fetchone() is not None:
        return

    admin = conn.execute(
        "SELECT id FROM users WHERE student_no = 'admin' LIMIT 1"
    ).fetchone()
    if admin is None:
        return
    admin_id = int(admin[0])

    for index, item in enumerate(DEMO_REVIEW_ITEMS, 1):
        student = conn.execute(
            "SELECT id, full_name FROM users WHERE student_no = ? LIMIT 1",
            (item["student_no"],),
        ).fetchone()
        if student is None:
            continue

        ref = f"LF-DEMO-RV-{index:02d}"
        submitted_at = item["submitted_at"]
        conn.execute(
            "INSERT OR IGNORE INTO reports (ref, user_id, kind, status, moderation_status,"
            " claim_state, item_name, category, location_area, location_detail, event_date,"
            " description, contact_info, created_at, updated_at, status_updated_at)"
            " VALUES (?, ?, 'found', 'returned', 'approved', 'returned', ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            (
                ref,
                admin_id,
                item["item"],
                item["category"],
                item["location"],
                "Reported found during campus demo",
                submitted_at[:10],
                f"Demo found-item record for an approved review of {item['item']}.",
                "Lost and Found Office",
                submitted_at,
                submitted_at,
                submitted_at,
            ),
        )
        report = conn.execute("SELECT id FROM reports WHERE ref = ? LIMIT 1", (ref,)).fetchone()
        if report is None:
            continue
        report_id = int(report[0])
        if conn.execute(
            "SELECT 1 FROM claims WHERE found_report_id = ? LIMIT 1", (report_id,)
        ).fetchone() is not None:
            continue

        explanation = (
            f"I described this {item['item'].lower()} and verified it with the office."
        )
        cur = conn.execute(
            "INSERT INTO claims (found_report_id, claimant_user_id, explanation,"
            " identifying_details, status, verified_by, verified_at, released_at,"
            " created_at, updated_at)"
            " VALUES (?, ?, ?, ?, 'returned', ?, ?, ?, ?, ?)",
            (
                report_id,
                int(student[0]),
                explanation,
                "Matched on category, location, and description during verification.",
                admin_id,
                submitted_at,
                submitted_at,
                submitted_at,
                submitted_at,
            ),
        )
        claim_id = int(cur.lastrowid)
        conn.execute(
            "INSERT INTO claim_history (claim_id, actor_id, action, previous_status,"
            " new_status, note, created_at) VALUES (?, ?, 'submitted', NULL, 'pending', ?, ?)",
            (claim_id, int(student[0]), "Claim submitted by student.", submitted_at),
        )
        conn.execute(
            "INSERT INTO claim_history (claim_id, actor_id, action, previous_status,"
            " new_status, note, created_at) VALUES (?, ?, 'released', 'approved', 'returned', ?, ?)",
            (claim_id, admin_id, "Item released to verified claimant.", submitted_at),
        )

        display_name = str(student[1]) if item["show_name"] else "Anonymous student"
        conn.execute(
            "INSERT OR IGNORE INTO reviews (student_id, claim_id, rating, feedback,"
            " display_name, show_name, approval_status, submitted_at, updated_at)"
            " VALUES (?, ?, ?, ?, ?, ?, 'approved', ?, ?)",
            (
                int(student[0]),
                claim_id,
                int(item["rating"]),
                item["feedback"],
                display_name,
                int(bool(item["show_name"])),
                submitted_at,
                submitted_at,
            ),
        )

    conn.execute(
        "INSERT OR REPLACE INTO app_settings (key, value) VALUES ('demo_reviews_seeded', '1')"
    )


def init_db() -> None:
    """Create the database/schema if missing and seed demo users once."""
    with open(SCHEMA_PATH, "r", encoding="utf-8") as fh:
        schema = fh.read()

    conn = connect()
    try:
        conn.executescript(schema)
        _ensure_columns(conn)
        _seed_lookup_tables(conn)
        # Ensure optional indexes exist on older database files.
        conn.executescript(
            """
            CREATE INDEX IF NOT EXISTS idx_reports_moderation ON reports (moderation_status);
            CREATE INDEX IF NOT EXISTS idx_notifications_claim ON notifications (claim_id);
            CREATE INDEX IF NOT EXISTS idx_claims_user_created ON claims (claimant_user_id, created_at);
            CREATE INDEX IF NOT EXISTS idx_claims_found_status ON claims (found_report_id, status);
            CREATE UNIQUE INDEX IF NOT EXISTS idx_claim_one_successful_per_item
              ON claims (found_report_id) WHERE status IN ('approved', 'returned');
            CREATE INDEX IF NOT EXISTS idx_claim_history_claim ON claim_history (claim_id, created_at);
            CREATE INDEX IF NOT EXISTS idx_match_reviews_match ON match_reviews (match_id, created_at);
            CREATE INDEX IF NOT EXISTS idx_audit_created ON audit_logs (created_at DESC, id DESC);
            INSERT OR IGNORE INTO schema_migrations (version) VALUES ('001_admin_dashboard');
            INSERT OR IGNORE INTO schema_migrations (version) VALUES ('002_claim_item_state');
            INSERT OR IGNORE INTO schema_migrations (version) VALUES ('003_notification_claim_link');
            INSERT OR IGNORE INTO schema_migrations (version) VALUES ('004_student_reviews');
            """
        )
        count = conn.execute("SELECT COUNT(*) FROM users").fetchone()[0]
        if count == 0:
            seed_demo_users(conn)
        seed_demo_reviews(conn)
        conn.commit()
    finally:
        conn.close()


if __name__ == "__main__":
    init_db()
    print(f"Database ready: {DB_PATH}")
