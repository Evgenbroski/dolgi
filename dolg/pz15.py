def add_repair_record(marka, zavod_izgotovitel, cena, data_remonta, dokument, master, summa_oplaty):
    conn = sqlite3.connect('telemaster.db')
    cursor = conn.cursor()

    insert_query = '''
    INSERT INTO Ремонт_телевизоров (marka, zavod_izgotovitel, cena, data_remonta, dokument, master, summa_oplaty)
    VALUES (?, ?, ?, ?, ?, ?, ?);
    '''

    cursor.execute(insert_query, (marka, zavod_izgotovitel, cena, data_remonta, dokument, master, summa_oplaty))

    conn.commit()
    conn.close()


add_repair_record('Samsung', 'Samsung Electronics', 1500.0, '2023-10-01', 'Р001', 'Иванов И.И.', 1500.0)
print("Запись успешно добавлена.")
