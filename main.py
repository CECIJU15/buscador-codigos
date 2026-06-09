from fastapi import FastAPI
import sqlite3

app = FastAPI()

@app.get("/")
def home():
    return {"estado": "activo"}

@app.get("/buscar")
def buscar(codigo: str):
    conn = sqlite3.connect("ensapack.db")
    cur = conn.cursor()

    cur.execute("""
        SELECT archivo, carpeta, id_original
        FROM codigos
        WHERE codigo = ?
    """, (codigo,))

    data = cur.fetchone()
    conn.close()

    if data:
        return {
            "codigo": codigo,
            "archivo": data[0],
            "carpeta": data[1],
            "id_original": data[2]
        }

    return {"error": "No encontrado"}