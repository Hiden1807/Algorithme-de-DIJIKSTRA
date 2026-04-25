import mysql.connector 

def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="", # À compléter
        database="kin_transport_db"
    )

def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()
    # Table des carrefours
    cursor.execute("CREATE TABLE IF NOT EXISTS lieux (id VARCHAR(100) PRIMARY KEY)")
    # Table des routes
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS routes (
            id INT AUTO_INCREMENT PRIMARY KEY,
            depart VARCHAR(100),
            arrivee VARCHAR(100),
            temps INT,
            FOREIGN KEY (depart) REFERENCES lieux(id) ON DELETE CASCADE,
            FOREIGN KEY (arrivee) REFERENCES lieux(id) ON DELETE CASCADE
        )
    """)
    conn.commit()
    cursor.close()
    conn.close()
