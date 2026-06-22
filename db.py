import pyodbc
import psycopg2

# SQL Server
def connect_sqlserver(ip, username, password, database):
    return pyodbc.connect(
        f"DRIVER={{ODBC Driver 17 for SQL Server}};"
        f"SERVER={ip},1433;"
        f"DATABASE={database};"
        f"UID={username};"
        f"PWD={password};"
    )

# PostgreSQL
def connect_postgres(ip, username, password, database):
    return psycopg2.connect(
        host=ip,
        database=database,
        user=username,
        password=password,
        port="5432"
    )