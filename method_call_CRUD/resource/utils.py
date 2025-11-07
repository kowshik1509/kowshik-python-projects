from common.config import get_connection

from datetime import datetime, date
from decimal import Decimal

def safe_serialize(value):
    if isinstance(value, (datetime, date)):
        return value.isoformat()  
    elif isinstance(value, Decimal):
        return float(value)
    elif isinstance(value, bytes):
        return value.decode('utf-8', errors='ignore')
    return value

def close_db(cursor, conn):
    if cursor:
        cursor.close()
    if conn:
        conn.close()

def CREATE(Database_name, Table_name, Values):
    conn = cursor = None
    try:
        conn = get_connection(Database_name)
        cursor = conn.cursor()
        cols = ', '.join(Values.keys())
        placeholders = ', '.join(['%s'] * len(Values))
        cursor.execute(
            f"INSERT INTO {Table_name} ({cols}) VALUES ({placeholders})",
            tuple(Values.values())
        )
        conn.commit()
        return {"message": f"Inserted data into {Table_name} successfully"}
    except Exception as e:
        return {"error": str(e)}
    finally:
        close_db(cursor, conn)


def READ(Database_name, Table_name, Conditions=None, Columns="*", OrderBy=None):
    conn = cursor = None
    try:
        conn = get_connection(Database_name)
        cursor = conn.cursor()
        query = f"SELECT {Columns} FROM {Table_name}"
        params = []

        if Conditions:
            where = ' AND '.join([f"{k}=%s" for k in Conditions.keys()])
            query += f" WHERE {where}"
            params = list(Conditions.values())

        if OrderBy:
            query += f" ORDER BY {OrderBy}"

        cursor.execute(query, tuple(params))
        rows = cursor.fetchall()
        cols = [desc[0] for desc in cursor.description]

        # Convert all values to JSON-safe types
        serialized_rows = []
        for r in rows:
            serialized_row = {k: safe_serialize(v) for k, v in zip(cols, r)}
            serialized_rows.append(serialized_row)

        return {"data": serialized_rows}

    except Exception as e:
        return {"error": str(e)}
    finally:
        close_db(cursor, conn)


def UPDATE(Database_name, Table_name, Updates, Conditions):
    conn = cursor = None
    try:
        conn = get_connection(Database_name)
        cursor = conn.cursor()
        set_clause = ', '.join([f"{k}=%s" for k in Updates.keys()])
        where = ' AND '.join([f"{k}=%s" for k in Conditions.keys()])
        cursor.execute(
            f"UPDATE {Table_name} SET {set_clause} WHERE {where}",
            tuple(Updates.values()) + tuple(Conditions.values())
        )
        conn.commit()
        return {"message": f"Updated data in {Table_name} successfully"}
    except Exception as e:
        return {"error": str(e)}
    finally:
        close_db(cursor, conn)


def DELETE(Database_name, Table_name, Conditions):
    conn = cursor = None
    try:
        conn = get_connection(Database_name)
        cursor = conn.cursor()
        where = ' AND '.join([f"{k}=%s" for k in Conditions.keys()])
        cursor.execute(
            f"DELETE FROM {Table_name} WHERE {where}",
            tuple(Conditions.values())
        )
        conn.commit()
        return {"message": f"Deleted record(s) from {Table_name} successfully"}
    except Exception as e:
        return {"error": str(e)}
    finally:
        close_db(cursor, conn)


# Methods registry
METHODS = {
    "CREATE": CREATE,
    "READ": READ,
    "UPDATE": UPDATE,
    "DELETE": DELETE,
}
