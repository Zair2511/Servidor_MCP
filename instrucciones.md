@
# Instrucciones para un servidor MCP 
## python --version

Muestra la version actual de python

## pyton -m venv mi_mcp_server
crea un entorno virtual

## Set-ExecutionPolicy -ExecutionPolicy Bypass  -Scope Process
Desbloquea la ejecución de script de terceros

## .\mi_mcp_server\Scripts\Activate.ps1
Comando para activar el entorno virtual 

## deactivate

Concluye y cierra el entorno virtual

## python -m pip install --ungrade pip
actualiza PIP

## Pip install fastmcp
Instala FastMCP: FastMCP

## pip install uv
Instala uv:es la alternativa mejorada del entorno virtual tradicional 

## pip install python-dotenv 
dotenv variables de entorno desde un archivo .env

## pip install openai
Paquete Utilizado para Conectarnos a ChatGPT

## pip install anthropic 
Instala el cliente de Antropic.

## python server.py
## fastmcp run server.py
Ejecuta y deja corriendo el servicio de MCP.Es justo cuando ejecutamos el archivo server.py

## npm install -g @modelcontextoprotocol\inspector
Instala la pagina web denominaada MCP inspector, previa instalación de node JS

## mcp-inspector
Comando para ejecutar el inspector MCP es la pagina wed

## Pdemos Instalar Algunas Dependencias:
pip install requests
pip install pandas
pip install numpy
pip install matplotlib
pip install sqlalchemy
pip install pydantic
pip install rich

## pip freeze > requirements.txt
crea una lista de requerimientos, algo similar a temer una lista de dependencias.

## pip install -r requerimients.txt
-Instala y ejecuta cada requerimiento registrado en al lista de requerimientos.

## npx @modelcontextprotocol\inspector fastmcp run server.py

Este comando reemplaza dos comandos anteriores: fastmcp run y mcp-inspector

