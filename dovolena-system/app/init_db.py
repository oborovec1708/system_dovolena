import sqlite3
import os
from app.core.config import settings
from app.core.security import hash_password

def initialize_database():
    # 1. Příprava složky a připojení
    os.makedirs(os.path.dirname(settings.DB_PATH), exist_ok=True)
    conn = sqlite3.connect(settings.DB_PATH)
    cursor = conn.cursor()
    
    # 2. Vytvoření tabulky UŽIVATELŮ
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY,
        email TEXT NOT NULL UNIQUE,
        hashed_password TEXT NOT NULL,
        is_admin INTEGER NOT NULL DEFAULT 0,
        is_super_admin INTEGER DEFAULT 0,
        remaining_days REAL,
        profile_picture_path TEXT NULL,
        name TEXT NOT NULL DEFAULT 'Uživatel',
        employment_type TEXT NOT NULL DEFAULT 'full_time'
    )
    """)
    
    # 3. Vytvoření tabulky DOVOLENÝCH
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS vacations (
        id INTEGER PRIMARY KEY,
        employee_id INTEGER NOT NULL,
        start_date TEXT NOT NULL,
        end_date TEXT NOT NULL,
        total_days REAL NOT NULL,
        status TEXT NOT NULL DEFAULT 'Pending',
        submitted_at TEXT NOT NULL,
        vacation_type TEXT NOT NULL DEFAULT 'days',
        FOREIGN KEY (employee_id) REFERENCES users (id)
    )
    """)
    
    # 4. DATABASE SEEDING: Vytvoření testovacích uživatelů
    # Zkontrolujeme, jestli už v tabulce nějaký uživatel neexistuje
    cursor.execute("SELECT COUNT(*) FROM users")
    if cursor.fetchone()[0] == 0:
        print("Databáze je prázdná. Vytvářím testovací uživatele...")
        
        # Společné jednoduché heslo pro všechny testovací účty
        test_password = hash_password("test1234")
        
        # Vložení Super Admina
        cursor.execute("""
            INSERT INTO users (email, hashed_password, is_admin, is_super_admin, remaining_days, name, employment_type)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, ("superadmin@test.cz", test_password, 0, 1, 20, "Test Super Admin", "full_time"))
        
        # Vložení běžného Admina
        cursor.execute("""
            INSERT INTO users (email, hashed_password, is_admin, is_super_admin, remaining_days, name, employment_type)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, ("admin@test.cz", test_password, 1, 0, 20, "Test Admin", "full_time"))

        # Vložení běžného Zaměstnance
        cursor.execute("""
            INSERT INTO users (email, hashed_password, is_admin, is_super_admin, remaining_days, name, employment_type)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, ("employee@test.cz", test_password, 0, 0, 20, "Test Zaměstnanec", "full_time"))
        
        print("Testovací účty (superadmin, admin, employee) s heslem 'test1234' byly vytvořeny!")
    else:
        print("Tabulky existují a obsahují data. Přeskakuji generování testovacích uživatelů.")
        
    conn.commit()
    conn.close()
    print("✅ Inicializace databáze byla úspěšně dokončena!")

if __name__ == "__main__":
    initialize_database()