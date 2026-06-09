from fastapi import FastAPI
import sqlite3

app = FastAPI()

@app.get("/")
def inicio():
    return {"estado":"activo"}

@app.get("/buscar")
def buscar(codigo: str):

    conn = sqlite3.connect("codigos.db")
    cur = conn.cursor()

    cur.execute("""
    SELECT archivo, carpeta, id_original
    FROM codigos
    WHERE codigo = ?
    """, (codigo,))

    dato = cur.fetchone()

    conn.close()

    if dato:

        return {
            "codigo": codigo,
            "archivo": dato[0],
            "carpeta": dato[1],
            "id": dato[2]
        }

    return {"resultado":"No encontrado"}