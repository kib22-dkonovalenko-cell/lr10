import psycopg2
from psycopg2 import Error


DB_CONFIG = {
    "user": "ford_user",
    "password": "ford_password",
    "host": "db",
    "port": "5432",
    "database": "ford_service"
}


def create_tables():

    commands = (
        """
        CREATE TABLE IF NOT EXISTS clients (
            client_id SERIAL PRIMARY KEY,
            company_name VARCHAR(100) NOT NULL,
            account_num VARCHAR(50),
            phone VARCHAR(20) NOT NULL,
            contact_person VARCHAR(100),
            address TEXT
        )
        """,
        """
        CREATE TABLE IF NOT EXISTS cars (
            car_id SERIAL PRIMARY KEY,
            model VARCHAR(50) CHECK (model IN ('fiesta', 'focus', 'fusion', 'mondeo')),
            new_price DECIMAL(10, 2),
            client_id INTEGER,
            FOREIGN KEY (client_id) REFERENCES clients (client_id) ON DELETE CASCADE
        )
        """,
        """
        CREATE TABLE IF NOT EXISTS repairs (
            repair_id SERIAL PRIMARY KEY,
            start_date DATE NOT NULL,
            car_id INTEGER,
            repair_type VARCHAR(50) CHECK (repair_type IN ('warranty', 'planned', 'overhaul')),
            hourly_rate DECIMAL(10, 2) NOT NULL,
            discount INTEGER CHECK (discount >= 0 AND discount <= 10),
            hours_needed INTEGER NOT NULL,
            FOREIGN KEY (car_id) REFERENCES cars (car_id) ON DELETE CASCADE
        )
        """
    )

    conn = None
    try:
        conn = psycopg2.connect(**DB_CONFIG)
        cur = conn.cursor()
        for command in commands:
            cur.execute(command)
        conn.commit()
        cur.close()
        print("Таблиці успішно створено.")
    except (Exception, Error) as error:
        print("Помилка при створенні таблиць:", error)
    finally:
        if conn: conn.close()


def insert_data():
    """Вставляє тестові дані в таблиці ЛР9."""
    sql_clients = """
    INSERT INTO clients (company_name, account_num, phone, contact_person, address) VALUES
    ('Alpha Corp', 'UA1001', '(044) 111-22-33', 'Ivanenko I.', 'Kyiv, Shevchenka 1'),
    ('Beta Ltd', 'UA1002', '(044) 222-33-44', 'Petrenko P.', 'Lviv, Franka 10'),
    ('Gamma Inc', 'UA1003', '(044) 333-44-55', 'Sydorenko S.', 'Odesa, Deribasivska 5'),
    ('Delta LLC', 'UA1004', '(044) 444-55-66', 'Kovalenko K.', 'Kharkiv, Sumska 12'),
    ('Epsilon Group', 'UA1005', '(044) 555-66-77', 'Melnyk M.', 'Dnipro, Yavornytskogo 20'),
    ('Zeta Individual', 'UA1006', '(050) 666-77-88', 'Bondar B.', 'Kyiv, Lesi Ukrainky 5')
    """

    sql_cars = """
    INSERT INTO cars (model, new_price, client_id) VALUES
    ('focus', 25000, 1),
    ('fiesta', 18000, 1),
    ('mondeo', 35000, 2),
    ('fusion', 22000, 3),
    ('focus', 26000, 4),
    ('mondeo', 36000, 5),
    ('fiesta', 17500, 6),
    ('fusion', 21000, 2)
    """

    sql_repairs = """
    INSERT INTO repairs (start_date, car_id, repair_type, hourly_rate, discount, hours_needed) VALUES
    ('2023-01-10', 1, 'planned', 500, 0, 5),
    ('2023-01-12', 2, 'warranty', 0, 0, 2),
    ('2023-02-01', 3, 'overhaul', 800, 5, 20),
    ('2023-02-15', 4, 'planned', 500, 2, 4),
    ('2023-03-05', 1, 'overhaul', 750, 10, 15),
    ('2023-03-10', 5, 'warranty', 0, 0, 3),
    ('2023-03-12', 6, 'planned', 600, 0, 6),
    ('2023-04-01', 7, 'planned', 450, 5, 4),
    ('2023-04-05', 8, 'warranty', 0, 0, 2),
    ('2023-04-20', 2, 'planned', 500, 0, 3),
    ('2023-05-01', 3, 'warranty', 0, 0, 5),
    ('2023-05-10', 4, 'overhaul', 800, 7, 25),
    ('2023-06-01', 5, 'planned', 550, 3, 4),
    ('2023-06-15', 6, 'overhaul', 900, 10, 30),
    ('2023-06-20', 7, 'warranty', 0, 0, 1)
    """

    conn = None
    try:
        conn = psycopg2.connect(**DB_CONFIG)
        cur = conn.cursor()

        cur.execute("TRUNCATE TABLE repairs, cars, clients RESTART IDENTITY CASCADE;")

        cur.execute(sql_clients)
        cur.execute(sql_cars)
        cur.execute(sql_repairs)

        conn.commit()
        cur.close()
        print("Дані успішно додано.")
    except (Exception, Error) as error:
        print("Помилка при вставці даних:", error)
    finally:
        if conn: conn.close()


if __name__ == "__main__":
    create_tables()
    insert_data()