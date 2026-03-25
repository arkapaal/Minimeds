import psycopg2
from datetime import datetime


DB_CONFIG = {
    "host": "localhost",
    "database": "medical_ai",
    "user": "postgres",
    "password": "acegamer12"
}


def get_connection():
    """
    Creates PostgreSQL connection
    """

    conn = psycopg2.connect(
        host=DB_CONFIG["host"],
        database=DB_CONFIG["database"],
        user=DB_CONFIG["user"],
        password=DB_CONFIG["password"]
    )

    return conn


def log_triage(symptoms, department, urgency, reasoning):
    """
    Stores triage decision in database
    """

    try:

        conn = get_connection()
        cursor = conn.cursor()

        query = """
        INSERT INTO triage_logs
        (symptoms, department, urgency, reasoning, timestamp)
        VALUES (%s, %s, %s, %s, %s)
        """

        cursor.execute(
            query,
            (
                symptoms,
                department,
                urgency,
                reasoning,
                datetime.now()
            )
        )

        conn.commit()

        cursor.close()
        conn.close()

        print("Triage log saved")

    except Exception as e:

        print("Database logging error:", e)