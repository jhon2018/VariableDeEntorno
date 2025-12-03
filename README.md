# SESSION 5
 Veremos variable de Entorno, subir codigo seguro

## INSTALAR
python -m venv .venv
python --version
pip install django python-decouple  -- 2 librerias


## VER TUS INSTALACIONES DENTRO DE (.venv)
pip list
python -m pip freeze > requirements.txt

## CREAR PROYECTO
django-admin startproject entorno_seguro

## COMPROBAR O LEVANTAR PROYECTO PARA VERIFICAR EL OK
python manage.py runserver

## AVISO: You have 18 unapplied migration(s)
python manage.py migrate --se crea por default db.sqlite3, podras modificarlo

## CREAR 
1. archivo .env -> crear varibles
2. ir settings.py -> remplazar las variables de entorno
3. encuentra la guia #1 #2 ... #3 en settings.py , te guias con el .env son sus variables.
4. una vez terminado las modificacion en setting.py
5. eliminamos el db.sqlite3 y ejecutamos migrate, y vamos a obtener la nueva bd como dice en #4
6. python manage.py migrate 
7. lo que logre.! fue el archivo .env no se sube a produccion y subes tu codigo sin ningun problema por que veran setting.py solo configuraciones. no el .env


## LUEGO CAMBIAMOS A OTRA BD QUE ES POSTGRESS
   
# INSTALAR 
1. pip install psycopg2-binary (recomendado para Django)
2. Crea bd en postgress dbseguridad
3. entorno_seguro> python manage.py startapp core
4. Dentro carpeta Core crear archivo urls.py
5. Ir models.py -> crear las clases que pasaran como tablas a la bd, mas adelante. solo paso 1# 

6. Luego eliminar carpeta migrations por que aremos otra vez la migracion a la bd 
7. ir a .env cambiar las variables conexion
8. cambiar en #5 settings.py a la par con .env
9. 'core' muy importante para que se cumpla la migracion setting.py #6
10. entorno_seguro> python manage.py makemigrations core  , a creado el modelo,  y se creo core/migrations/0001_initial.py  revisar.

11. entorno_seguro> python manage.py migrate

12. revisas la tabla creada en postgress, y si fue con exito. lograstes proteger tus variables de conexion en settings.py quien lo vea no sabra tu autenticacion solo vera configuraciones , nunca compartas el .env

## PARA NO OLVIDARSE
1. ir core/admin.py registrar el modelo en el Admin de django
2. entorno_seguro> python manage.py createsuperuser
3. acceso al panel de admin jveras | 47736559 
4. python manage.py runserver
5. http://127.0.0.1:8000/admin/