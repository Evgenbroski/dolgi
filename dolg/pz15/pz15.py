import sqlite3


conn = sqlite3.connect('telemaster.db')
cursor = conn.cursor()


cursor.execute('''
CREATE TABLE IF NOT EXISTS RemontTelevizorov (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    marka TEXT NOT NULL,
    zavod_izgotovitel TEXT NOT NULL,
    cena REAL NOT NULL,
    data_remonta DATE NOT NULL,
    dokument TEXT NOT NULL,
    master TEXT NOT NULL,
    summa_oplaty REAL NOT NULL
);
''')

def insert_data(marka, zavod_izgotovitel, cena, data_remonta, dokument, master, summa_oplaty):
    cursor.execute('''
    INSERT INTO RemontTelevizorov (marka, zavod_izgotovitel, cena, data_remonta, dokument, master, summa_oplaty)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', (marka, zavod_izgotovitel, cena, data_remonta, dokument, master, summa_oplaty))
    conn.commit()

insert_data('Samsung', 'Samsung Electronics', 1500.00, '2023-10-01', 'DOC123', 'Иванов И.И.', 1500.00)

def fetch_all_data():
    cursor.execute('SELECT * FROM RemontTelevizorov')
    rows = cursor.fetchall()
    for row in rows:
        print(row)

def fetch_by_marka(marka):
    cursor.execute('SELECT * FROM RemontTelevizorov WHERE marka = ?', (marka,))
    rows = cursor.fetchall()
    for row in rows:
        print(row)

def total_summa_oplaty():
    cursor.execute('SELECT SUM(summa_oplaty) FROM RemontTelevizorov')
    total = cursor.fetchone()[0]
    print(f'Общая сумма оплат: {total}')

# Примеры выполнения запросов
print("Все записи о ремонте:")
fetch_all_data()

print("\nРемонты марки Samsung:")
fetch_by_marka('Samsung')

total_summa_oplaty()

# Закрытие соединения с базой данных
conn.close()
