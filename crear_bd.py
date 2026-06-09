import os
import csv
import sqlite3

conn = sqlite3.connect("codigos.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS codigos(
    codigo TEXT PRIMARY KEY,
    archivo TEXT,
    carpeta TEXT,
    id_original INTEGER
)
""")

ruta_base = "csvs"

for carpeta in os.listdir(ruta_base):

    ruta_carpeta = os.path.join(ruta_base, carpeta)

    if not os.path.isdir(ruta_carpeta):
        continue

    for archivo in os.listdir(ruta_carpeta):

        if not archivo.endswith(".csv"):
            continue

        ruta_csv = os.path.join(ruta_carpeta, archivo)

        print("Leyendo:", ruta_csv)

        with open(ruta_csv, encoding="utf-8") as f:

            reader = csv.DictReader(f)

            for fila in reader:

                try:

                    cur.execute("""
                    INSERT OR IGNORE INTO codigos
                    VALUES (?,?,?,?)
                    """, (
                        fila["CAMPO"],
                        archivo,
                        carpeta,
                        fila["ID"]
                    ))

                except:
                    pass

conn.commit()
conn.close()

print("Base de datos creada")