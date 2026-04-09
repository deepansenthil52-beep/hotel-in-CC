import psycopg2
from psycopg2 import sql

def create_db():
    try:
        # Connect to the default 'postgres' database to create the new one
        conn = psycopg2.connect(
            dbname='postgres',
            user='postgres',
            password='1234',
            host='localhost',
            port='5432'
        )
        conn.autocommit = True
        cur = conn.cursor()
        
        # Check if hoteldb exists
        cur.execute("SELECT 1 FROM pg_catalog.pg_database WHERE datname = 'hoteldb'")
        exists = cur.fetchone()
        
        if not exists:
            cur.execute(sql.SQL("CREATE DATABASE {}").format(sql.Identifier('hoteldb')))
            print("Database 'hoteldb' created successfully.")
        else:
            print("Database 'hoteldb' already exists.")
            
        cur.close()
        conn.close()
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    create_db()
