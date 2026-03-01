### ViewSets + Routers	CRUD completo con mínimo código

~~~
pwd: /Users/desarrollador/development/2026/apis/django-drf-api-patterns/backend/users_viewset
url: http://127.0.0.1:8000/apiViewSet/users/
~~~

~~~
cd /Users/desarrollador/development/2026/apis/django-drf-api-patterns
source venv/bin/activate
which python 
cd backend
python manage.py runserver
~~~

Ejemplo de payload para insertar (POST /users/)

~~~json
json{
    "username": "juanperez",
    "email": "juan@example.com",
    "password": "miPassword123",
    "first_name": "Juan",
    "last_name": "Pérez"
}
~~~



### En resumen el flujo es:

~~~
Request ──► urls.py ──► views.py ──► serializers.py ──► DB
                                                         │
Response ◄─────────── views.py ◄─── serializers.py ◄────┘
~~~

El serializer es el intermediario clave, se encarga de validar los datos de entrada y formatear la respuesta de salida.


## Opciones para testear el endpoint:

1. Browsable API de DRF (la más fácil)

	http://127.0.0.1:8000/users/

	DRF tiene una interfaz web integrada donde puedes hacer POST directamente.

2. curl (terminal)


~~~
curl -X POST http://127.0.0.1:8000/api_ModelViewSet/users/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "juanperez",
    "email": "juan@example.com",
    "password": "miPassword123",
    "first_name": "Juan",
    "last_name": "Pérez"
  }'
~~~

3. Postman

4. Test automatizado con Django (recomendado en producción)


¿Cuál usar?

| Herramienta | Cuándo |
|---|---|
| Browsable API | Desarrollo rápido |
| curl | Terminal, scripts rápidos |
| Postman | Explorar y documentar la API |
| APITestCase | Producción, CI/CD, automatización |



~~~
backend/
├── manage.py
├── backend/                        ← configuración principal
│   ├── settings.py
│   └── urls.py
│
├── users_generic/
│   ├── __init__.py
│   ├── models.py
│   ├── views.py
│   ├── serializers.py
│   ├── urls.py
│   └── tests.py                 ← ✅ aquí van los tests de users_generic
│
├── users_viewset/
│   ├── __init__.py
│   ├── models.py
│   ├── views.py
│   ├── serializers.py
│   ├── urls.py
│   └── tests.py                 ← ✅ aquí van los tests de users_viewset

~~~

Ejecutar los tests

~~~python
# Todos los tests del proyecto
python manage.py test

# Solo los tests de una app
python manage.py test users_viewset

# Solo una clase específica
python manage.py test users_viewset.tests.UserCreateTest

# Solo un método específico
python manage.py test users_viewset.tests.UserCreateTest.test_crear_usuario
~~~



## Notas

El password se guarda hasheado gracias a `create_user`. Si usaras create normal, se guardaría en texto plano, lo cual es un error de seguridad.

~~~
# Sin override - DRF hace esto internamente:
User.objects.create(
    username="juan",
    password="miPassword123"  # ⚠️ guarda en TEXTO PLANO
)

# Con override - tú controlas:
User.objects.create_user(
    username="juan",
    password="miPassword123"  # ✅ guarda HASHEADO: $pbkdf2-sha256$...
)


Sin create()                    Con create()
─────────────────────────────────────────────────────
DRF usa .save()                 Tú usas create_user()
password en texto plano ❌      password hasheado    ✅
~~~

Regla general

<table>
    <tr>
        <th>Situación</th>
        <th>¿Necesitas override?</th>
    </tr>
    <tr>
        <td>Modelos normales (Producto, Nota, etc.)</td>
        <td>❌ No</td>
    </tr>
    <tr>
        <td>Modelo User de Django</td>
        <td>✅ Sí, por el password</td>
    </tr>
    <tr>
        <td>Lógica especial al crear (enviar email, etc.)</td>
        <td>✅ Sí</td>
    </tr>
    <tr>
        <td>Validaciones extra</td>
        <td>✅ Sí</td>
    </tr>
</table>


## class UserCreateTest(APITestCase):


Significa que `UserCreateTest` **hereda** de `APITestCase`.

```
APITestCase          ← Clase Base (padre)
     │
     │  hereda
     ▼
UserCreateTest       ← Clase Hija
```