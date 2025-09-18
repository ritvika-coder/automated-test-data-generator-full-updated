import psycopg2
from .data_generator import generate_test_data

def seed_database():
    conn = psycopg2.connect(dbname='testdb', user='test', password='test', host='db')
    cur = conn.cursor()
    cur.execute('CREATE TABLE IF NOT EXISTS test_data (name TEXT, email TEXT, date DATE, amount INT);')
    for row in generate_test_data(20):
        cur.execute('INSERT INTO test_data VALUES (%s,%s,%s,%s)', (row['name'], row['email'], row['date'], row['amount']))
    conn.commit()
    cur.close()
    conn.close()

if __name__ == "__main__":
    seed_database()
