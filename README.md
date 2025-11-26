# SESSION 5
 Veremos variable de Entorno

## INSTALAR
python -m venv .venv
python --version
pip install django python-decouple


## VER TUS INSTALACIONES DENTRO DE (.venv)
pip list
python -m pip freeze > requirements.txt

## CREAR PROYECTO
django-admin startproject entorno_seguro

## COMPROBAR O LEVANTAR PROYECTO
python manage.py runserver

## AVISO: You have 18 unapplied migration(s)
python manage.py migrate

## CREAR 
1. archivo .env -> crear varibles
2. ir settings.py -> remplazar las variables de entorno
3. encuentra la guia #1 #2 ... #3 en settings.py
4. una vez terminado las modificacion en setting.py
5. eliminamos el db.sqlite3 y ejecutamos migrate
6. python manage.py migrate 
7. lo que logre.! fue el archivo .env no se sube a produccion


## LUEGO CAMBIAMOS A OTRA BD QUE ES POSTGRESS
   
# INSTALAR 
pip install psycopg2-binary


