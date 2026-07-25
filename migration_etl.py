import sqlite3
from datetime import datetime

# تحديد أسماء ملفات قواعد البيانات (المحلية)
SOURCE_DB = "source_laravel.db"
TARGET_DB = "target_react_php.db"

def init_databases():
    """محاكاة إنشاء قواعد البيانات وهياكل الجداول بناءً على ملفات الـ SQL"""
    # 1. إنشاء قاعدة بيانات المصدر القديمة وضخ بيانات تجريبية
    conn_src = sqlite3.connect(SOURCE_DB)
    cursor_src = conn_src.cursor()
    cursor_src.execute("""
    CREATE TABLE IF NOT EXISTS legacy_users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        full_name TEXT NOT NULL,
        email TEXT NOT NULL UNIQUE,
        created_at TEXT NOT NULL
    );
    """)
    # ضخ بيانات تجريبية إذا كان الجدول فارغاً
    cursor_src.execute("SELECT COUNT(*) FROM legacy_users")
    if cursor_src.fetchone()[0] == 0:
        cursor_src.executemany("""
        INSERT INTO legacy_users (full_name, email, created_at) VALUES (?, ?, ?);
        """, [
            ('Mohamed Mahmoud', 'mohamed@example.com', '2025-01-10 10:00:00'),
            ('Ahmed Ali', 'ahmed@example.com', '2025-02-15 11:30:00'),
            ('John Doe', 'john@example.com', '2025-03-20 09:15:00')
        ])
        conn_src.commit()
    conn_src.close()

    # 2. إنشاء قاعدة البيانات الجديدة المستهدفة
    conn_tgt = sqlite3.connect(TARGET_DB)
    cursor_tgt = conn_tgt.cursor()
    cursor_tgt.execute("""
    CREATE TABLE IF NOT EXISTS migrated_users (
        user_id INTEGER PRIMARY KEY,
        first_name TEXT NOT NULL,
        last_name TEXT NOT NULL,
        email TEXT NOT NULL UNIQUE,
        migration_date TEXT NOT NULL,
        is_verified INTEGER DEFAULT 1
    );
    """)
    conn_tgt.commit()
    conn_tgt.close()

def run_migration_pipeline():
    """عملية الـ ETL لنقل البيانات والحفاظ على سلامتها"""
    print("🔄 البدء في عملية نقل البيانات (Database Migration)...")
    
    # الاتصال بقاعدتي البيانات
    conn_src = sqlite3.connect(SOURCE_DB)
    conn_tgt = sqlite3.connect(TARGET_DB)
    
    cursor_src = conn_src.cursor()
    cursor_tgt = conn_tgt.cursor()
    
    # 1. Extract: سحب البيانات من النظام القديم
    cursor_src.execute("SELECT id, full_name, email FROM legacy_users;")
    legacy_data = cursor_src.fetchall()
    
    migrated_count = 0
    
    for row in legacy_data:
        user_id, full_name, email = row
        
        # 2. Transform: معالجة البيانات وفصل الاسم الأول عن اسم العائلة
        # لضمان عدم حدوث خطأ إذا كان الاسم يحتوي على مقطع واحد فقط
        name_parts = full_name.strip().split(' ', 1)
        first_name = name_parts[0]
        last_name = name_parts[1] if len(name_parts) > 1 else "N/A"
        
        current_date = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        
        # 3. Load: حقن البيانات في النظام الجديد مع فحص الـ Data Integrity
        try:
            cursor_tgt.execute("""
            INSERT INTO migrated_users (user_id, first_name, last_name, email, migration_date)
            VALUES (?, ?, ?, ?, ?);
            """, (user_id, first_name, last_name, email, current_date))
            migrated_count += 1
        except sqlite3.IntegrityError:
            # تخطي السجل إذا كان الإيميل مكرراً لمنع انهيار الـ Pipeline
            print(f"⚠️ تنبيه: الإيميل {email} مكرر أو منقول مسبقاً. تم تخطيه للحفاظ على سلامة البيانات.")
            
    conn_tgt.commit()
    
    conn_src.close()
    conn_tgt.close()
    
    print(f"✅ اكتملت العملية بنجاح! تم نقل {migrated_count} سجل بنجاح إلى النظام الجديد.")

if __name__ == "__main__":
    init_databases()
    run_migration_pipeline()
