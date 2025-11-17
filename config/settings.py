INSTALLED_APPS = [
    # ...
    'students',
]

TEMPLATES = [
    {
        # ...
        'APP_DIRS': True,   # importante para que lea templates de la app
        'DIRS': [],         # puedes dejarlo vacío si usas templates dentro de la app
    },
]