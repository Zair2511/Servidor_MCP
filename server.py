import os
import mysql.connector
from mysql.connector import Error
from dotenv import load_dotenv
from fastmcp import FastMCP
from google import genai

load_dotenv(dotenv_path=os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env"))

mcp = FastMCP("Servidor Demo")

cliente_ia = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def conectar_bd():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME"),
    )


@mcp.tool
def suma(a: int, b: int) -> int:
    return a + b


@mcp.tool
def saludar(nombre: str) -> str:
    return f"Hola {nombre}"


@mcp.tool
def crear_archivo(nombre_archivo: str, contenido: str) -> str:
    try:
        with open(nombre_archivo, "w", encoding="utf-8") as archivo:
            archivo.write(contenido)
        return f"Archivo '{nombre_archivo}' creado correctamente"

    except Exception as e:
        return f"Error: {str(e)}"


@mcp.tool
def consultar_bd(consulta: str) -> str:
    try:
        conexion = conectar_bd()
        cursor = conexion.cursor()
        cursor.execute(consulta)
        resultados = cursor.fetchall()
        cursor.close()
        conexion.close()
        return str(resultados)

    except Error as e:
        return f"Error de base de datos: {str(e)}"


@mcp.tool
def preguntar_ia(prompt: str) -> str:
    try:
        respuesta = cliente_ia.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )
        return respuesta.text

    except Exception as e:
        return f"Error al conectar con la IA: {str(e)}"


if __name__ == "__main__":
    mcp.run()