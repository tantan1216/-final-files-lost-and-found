-- 003_notification_claim_link
-- Associates claim-related notifications with the exact claim request.

ALTER TABLE notifications ADD COLUMN claim_id INTEGER DEFAULT NULL
  REFERENCES claims(id) ON DELETE SET NULL;

CREATE INDEX IF NOT EXISTS idx_notifications_claim ON notifications (claim_id);
