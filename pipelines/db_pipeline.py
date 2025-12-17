import psycopg2
import os

def insert_health_data(data):
    try:
        conn = psycopg2.connect(
            dbname=os.getenv("DB_NAME"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            host=os.getenv("DB_HOST"),
            port=os.getenv("DB_PORT")
        )
    
    except Exception as e:
        print(str("Database Connection Error: ", e))
    
    cur = conn.cursor()

    cur.execute(
        """
        INSERT INTO website_health
        (website_name, url, status_code, response_time_ms, is_up, status)
        VALUES (%s, %s, %s, %s, %s, %s)
        """, (
            data["name"],
            data["url"],
            data["status_code"],
            data["response_time"],
            data["is_up"],
            data["status"]
        )
    )
    
    conn.commit()
    cur.close()
    conn.close()