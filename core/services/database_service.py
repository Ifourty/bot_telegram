
def connect_to_db():
    import os
    import mysql.connector
    from mysql.connector import Error
    from dotenv import load_dotenv

    load_dotenv()

    try:
        connection = mysql.connector.connect(
            host=os.getenv("DB_HOST"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            database=os.getenv("DB_DATABASE")
        )
        if connection.is_connected():
            return connection
    except Error as e:
        print(f"Error while connecting to MySQL: {e}")
        return None
    
def close_db_connection(connection):
    if connection and connection.is_connected():
        connection.close() 

def insert_one(data : dict, table : str):
    connection = connect_to_db()
    if not connection:
        return False

    cursor = connection.cursor()
    placeholders = ', '.join(['%s'] * len(data))
    columns = ', '.join(data.keys())
    sql = f"INSERT INTO {table} ({columns}) VALUES ({placeholders})"
    try:
        cursor.execute(sql, list(data.values()))
        connection.commit()
        return True
    except Exception as e:
        print(f"Error inserting data: {e}")
        return False
    finally:
        cursor.close()
        close_db_connection(connection)

def insert_many(data_list : list[dict], table : str):
    if not data_list:
        return False

    connection = connect_to_db()
    if not connection:
        return False

    cursor = connection.cursor()
    placeholders = ', '.join(['%s'] * len(data_list[0]))
    columns = ', '.join(data_list[0].keys())
    sql = f"INSERT INTO {table} ({columns}) VALUES ({placeholders})"
    values = [tuple(data.values()) for data in data_list]
    try:
        cursor.executemany(sql, values)
        connection.commit()
        return True
    except Exception as e:
        print(f"Error inserting multiple data: {e}")
        return False
    finally:
        cursor.close()
        close_db_connection(connection)

def fetch_db(query: str, params: tuple = ()):
    connection = connect_to_db()
    if not connection:
        return None

    cursor = connection.cursor(dictionary=True)
    try:
        cursor.execute(query, params)
        results = cursor.fetchall()
        return results
    except Exception as e:
        print(f"Error fetching data: {e}")
        return None
    finally:
        cursor.close()
        close_db_connection(connection)