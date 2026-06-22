from flask import Flask, render_template, request, redirect, url_for
from db import connect_sqlserver, connect_postgres

app = Flask(__name__)

# CONFIG DATABASE
DATABASES = {
    "SQL Server A": {
        "type": "sqlserver",
        "ip": "10.147.17.74",
        "user": "database_evan",
        "pass": "002",
        "db": "komter_evan"
    },
    "SQL Server B": {
        "type": "sqlserver",
        "ip": "10.147.17.21",
        "user": "falaharifianto",
        "pass": "komter123",
        "db": "KOMTER"
    },
    "PostgreSQL": {
        "type": "postgres",
        "ip": "10.147.17.39", 
        "user": "wonkirenkjembatan",
        "pass": "001",
        "db": "Komtergaul"
    }
}

TABLES = ["Mahasiswa", "DOSEN", "MATKUL", "KULIAH"]

# Mapping tabel dengan primary key dan kolom
TABLE_CONFIG = {
    "Mahasiswa": {"pk": "NIM", "columns": ["NIM", "Nama", "Alamat"]},
    "DOSEN": {"pk": "NIP", "columns": ["NIP", "Nama", "Alamat"]},
    "MATKUL": {"pk": "KodeMK", "columns": ["KodeMK", "NamaMK", "SKS", "Semester"]},
    "KULIAH": {"pk": "ID", "columns": ["ID", "NIM", "NIP", "KodeMK", "Nilai"]}
}

@app.route("/", methods=["GET", "POST"])
def index():
    data = []
    columns = []
    
    # Ambil dari query string (GET) atau form (POST)
    db_choice = request.args.get("db", "")
    table_choice = request.args.get("table", "")
    
    if request.method == "POST":
        db_choice = request.form.get("db", "")
        table_choice = request.form.get("table", "")

    if db_choice and table_choice:
        config = DATABASES.get(db_choice)
        
        try:
            # 🔹 SQL Server
            if config["type"] == "sqlserver":
                conn = connect_sqlserver(
                    config["ip"],
                    config["user"],
                    config["pass"],
                    config["db"]
                )
                cursor = conn.cursor()
                cursor.execute(f"SELECT * FROM {table_choice}")

            # 🔹 PostgreSQL
            elif config["type"] == "postgres":
                conn = connect_postgres(
                    config["ip"],
                    config["user"],
                    config["pass"],
                    config["db"]
                )
                cursor = conn.cursor()
                cursor.execute(f"SELECT * FROM {table_choice.lower()}")

            rows = cursor.fetchall()
            columns = [col[0] for col in cursor.description]
            data = rows

            conn.close()

        except Exception as e:
            print("Error:", e)

    return render_template(
        "index.html",
        data=data,
        columns=columns,
        databases=list(DATABASES.keys()),
        tables=TABLES,
        selected_db=db_choice,
        selected_table=table_choice
    )


@app.route("/add", methods=["POST"])
def add_data():
    try:
        db_choice = request.form.get("db")
        table_choice = request.form.get("table")
        config = DATABASES.get(db_choice)
        
        # Get form data
        form_data = {}
        table_config = TABLE_CONFIG.get(table_choice, {})
        columns = table_config.get("columns", [])
        
        for col in columns:
            if col != "ID":  # Skip auto-increment ID
                form_data[col] = request.form.get(col, "")
        
        # Build INSERT query
        col_names = ", ".join(form_data.keys())
        values = list(form_data.values())
        
        if config["type"] == "sqlserver":
            value_placeholders = ", ".join([f"'{v}'" for v in values])
            query = f"INSERT INTO {table_choice} ({col_names}) VALUES ({value_placeholders})"
            conn = connect_sqlserver(config["ip"], config["user"], config["pass"], config["db"])
            cursor = conn.cursor()
            cursor.execute(query)
        else:
            placeholders = ", ".join(["%s" for _ in values])
            query = f"INSERT INTO {table_choice.lower()} ({col_names}) VALUES ({placeholders})"
            conn = connect_postgres(config["ip"], config["user"], config["pass"], config["db"])
            cursor = conn.cursor()
            cursor.execute(query, tuple(values))
        
        conn.commit()
        conn.close()
        
    except Exception as e:
        print("Error adding data:", e)
    
    return redirect(url_for("index", db=db_choice, table=table_choice))


@app.route("/delete", methods=["POST"])
def delete_data():
    try:
        db_choice = request.form.get("db")
        table_choice = request.form.get("table")
        pk_value = request.form.get("pk_value")
        pk_column = TABLE_CONFIG.get(table_choice, {}).get("pk", "")
        
        config = DATABASES.get(db_choice)
        
        if config["type"] == "sqlserver":
            query = f"DELETE FROM {table_choice} WHERE {pk_column} = '{pk_value}'"
            conn = connect_sqlserver(config["ip"], config["user"], config["pass"], config["db"])
        else:
            query = f"DELETE FROM {table_choice.lower()} WHERE {pk_column} = %s"
            conn = connect_postgres(config["ip"], config["user"], config["pass"], config["db"])
        
        cursor = conn.cursor()
        
        if config["type"] == "sqlserver":
            cursor.execute(query)
        else:
            cursor.execute(query, (pk_value,))
        
        conn.commit()
        conn.close()
        
    except Exception as e:
        print("Error deleting data:", e)
    
    return redirect(url_for("index", db=db_choice, table=table_choice))


@app.route("/update", methods=["POST"])
def update_data():
    try:
        db_choice = request.form.get("db")
        table_choice = request.form.get("table")
        pk_value = request.form.get("pk_value")
        pk_column = TABLE_CONFIG.get(table_choice, {}).get("pk", "")
        
        config = DATABASES.get(db_choice)
        table_config = TABLE_CONFIG.get(table_choice, {})
        columns = table_config.get("columns", [])
        
        # Build UPDATE query
        set_clause_parts = []
        values = []
        
        for col in columns:
            if col != pk_column and col != "ID":
                val = request.form.get(col, "")
                if config["type"] == "sqlserver":
                    set_clause_parts.append(f"{col} = '{val}'")
                else:
                    set_clause_parts.append(f"{col} = %s")
                    values.append(val)
        
        set_clause = ", ".join(set_clause_parts)
        
        if config["type"] == "sqlserver":
            query = f"UPDATE {table_choice} SET {set_clause} WHERE {pk_column} = '{pk_value}'"
            conn = connect_sqlserver(config["ip"], config["user"], config["pass"], config["db"])
            cursor = conn.cursor()
            cursor.execute(query)
        else:
            values.append(pk_value)
            query = f"UPDATE {table_choice.lower()} SET {set_clause} WHERE {pk_column} = %s"
            conn = connect_postgres(config["ip"], config["user"], config["pass"], config["db"])
            cursor = conn.cursor()
            cursor.execute(query, tuple(values))
        
        conn.commit()
        conn.close()
        
    except Exception as e:
        print("Error updating data:", e)
    
    return redirect(url_for("index", db=db_choice, table=table_choice))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)