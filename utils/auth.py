import sqlite3
import hashlib


DB_PATH = "database/medical.db"



def hash_password(password):

    return hashlib.sha256(
        password.encode()
    ).hexdigest()



def register_user(
        full_name,
        email,
        password
):

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()


    try:

        cursor.execute(
            """
            INSERT INTO users
            (
                full_name,
                email,
                password
            )
            VALUES(?,?,?)
            """,
            (
                full_name,
                email,
                hash_password(password)
            )
        )


        conn.commit()

        return True


    except sqlite3.IntegrityError:

        return False


    finally:

        conn.close()



def login_user(
        email,
        password
):

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()


    cursor.execute(
        """
        SELECT
        id,
        full_name

        FROM users

        WHERE email=?
        AND password=?

        """,
        (
            email,
            hash_password(password)
        )
    )


    user = cursor.fetchone()


    conn.close()


    return user