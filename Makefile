# === Atajos para comandos de Django ===

# Levantar servidor de desarrollo
run:
	python manage.py runserver

# Crear y aplicar migraciones
migrate:
	python manage.py makemigrations
	python manage.py migrate

# Abrir shell interactiva de Django
shell:
	python manage.py shell

# Poblar datos de prueba con el script en docs/
seed:
	python manage.py shell < docs/shell_script.py

# Ejecutar tests con pytest
test:
	pytest -q
