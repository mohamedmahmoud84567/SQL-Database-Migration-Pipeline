-- جدول المستخدمين الجديد (مقسم واحترافي)
CREATE TABLE IF NOT EXISTS migrated_users (
    user_id INTEGER PRIMARY KEY,
    first_name TEXT NOT NULL,
    last_name TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE,
    migration_date TEXT NOT NULL,
    is_verified INTEGER DEFAULT 1
);
