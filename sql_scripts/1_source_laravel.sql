-- جدول المستخدمين القديم (تأتي الأسماء كاملة في حقل واحد)
CREATE TABLE IF NOT EXISTS legacy_users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    full_name TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE,
    created_at TEXT NOT NULL
);

-- حقن بيانات قديمة عشوائية للمحاكاة
INSERT INTO legacy_users (full_name, email, created_at) VALUES 
('Mohamed Mahmoud', 'mohamed@example.com', '2025-01-10 10:00:00'),
('Ahmed Ali', 'ahmed@example.com', '2025-02-15 11:30:00'),
('John Doe', 'john@example.com', '2025-03-20 09:15:00');
