# Plataforma Académica (Django) - M7_AE3_ABPRO

Proyecto de ejemplo para moldelar:
- Profesor <--> Curso (1:N con CASCADE)
- Estudiante <--> Curso(M:N vía `Inscripcion` con datos extra)
- Estudiante <--> Perfil (1:1 con CASCADE)

Incluye admin, migraciones, script de validación en shell y test mínimo.


## Puesta en marcha
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## Validación por consola

```bash 
python manage.py shell < docs/shell_script.py
```

## Pruebas 
```bash
pytest -q
```


**Makefile** :

```bash
cat > Makefile << 'EOF'
run:
\tpython manage.py runserver
migrate:
\tpython manage.py migrate
makemigrations:
\tpython manage.py makemigrations
shell:
\tpython manage.py shell
seed:
\tpython manage.py shell < docs/shell_script.py
test:
\tpytest -q
EOF
```