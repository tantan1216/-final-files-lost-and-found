-- 004_student_reviews
-- Stores student feedback for successfully returned claims. The UNIQUE
-- constraint on claim_id allows only one review per completed claim.

CREATE TABLE IF NOT EXISTS reviews (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  student_id INTEGER NOT NULL,
  claim_id INTEGER NOT NULL,
  rating INTEGER NOT NULL CHECK (rating BETWEEN 1 AND 5),
  feedback TEXT NOT NULL,
  display_name TEXT NOT NULL DEFAULT 'Anonymous student',
  show_name INTEGER NOT NULL DEFAULT 1 CHECK (show_name IN (0, 1)),
  approval_status TEXT NOT NULL DEFAULT 'pending'
    CHECK (approval_status IN ('pending', 'approved', 'rejected')),
  submitted_at TEXT NOT NULL DEFAULT (datetime('now', 'localtime')),
  updated_at TEXT NOT NULL DEFAULT (datetime('now', 'localtime')),
  FOREIGN KEY (student_id) REFERENCES users(id) ON DELETE CASCADE,
  FOREIGN KEY (claim_id) REFERENCES claims(id) ON DELETE CASCADE,
  UNIQUE (claim_id)
);

CREATE INDEX IF NOT EXISTS idx_reviews_status_submitted ON reviews (approval_status, submitted_at);
CREATE INDEX IF NOT EXISTS idx_reviews_student ON reviews (student_id, submitted_at);
