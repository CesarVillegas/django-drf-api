## APIs en Django

Las formas de crear APIs en Django

### Nivel 1: ¿Qué librería/herramienta usas?

Aquí están las 3 opciones principales:

<table>
    <tr>
        <td><strong>Herramienta</strong></td>
        <td><strong>Descripción</strong></td>
    </tr>
    <tr>
        <td>Django REST Framework (DRF)</td>
        <td>La más popular, para APIs REST</td>
    </tr>
    <tr>
        <td>Django Ninja</td>   
        <td>Más moderna, basada en type hints</td>
    </tr>
    <tr>
        <td>Graphene-Django</td>
        <td>Para APIs GraphQL</td>
    </tr>
</table>

### Nivel 2: Dentro de DRF, ¿cómo escribes las vistas?

Una vez que eliges DRF, tienes 4 formas de escribir los endpoints, de menor a mayor abstracción:

<table>
    <tr>
        <td><strong>Forma</strong></td>
        <td><strong>Cuándo usarla</strong></td>
    </tr>   
    <tr>
        <td>@api_view (FBV)</td>
        <td>APIs simples, lógica personalizada</td> 
    </tr>
    <tr>
        <td>APIView (CBV)</td>
        <td>Más control, lógica mediana</td>
    </tr>
    <tr>
        <td>GenericAPIView + Mixins</td>
        <td>Operaciones CRUD reutilizables</td>
    </tr>
    <tr>
        <td><b>ViewSets + Routers</b></td>
        <td><b>CRUD completo con mínimo código</b></td>
    </tr>
</table>


### Resumen claro

Las 4 formas (**FBV, APIView, Mixins, ViewSets**) no son alternativas a DRF, sino estilos que existen dentro de DRF.

En producción la combinación más común es **DRF + ViewSets**, porque con pocas líneas tienes un CRUD completo y bien estructurado.


### Resumen concreto
Si estuvieras arrancando un proyecto en producción hoy, la estructura recomendada sería usar **ModelViewSet** como base, sobreescribir solo lo que necesitas cambiar (por ejemplo get_queryset para filtrar por usuario, o perform_create para asignar el owner automáticamente), y reservar APIView para los endpoints que tienen lógica que no encaja en el modelo CRUD. Los FBV y los Mixins en producción son menos frecuentes: los FBV quedan para scripts o utilidades internas, y los Mixins son útiles solo cuando quieres un ViewSet que exponga algunas operaciones pero no todas (por ejemplo, solo lectura).

### Endpoints generados automáticamente

<table>
<tr>
<td>Método</td>
<td>URL</td>
<td>Acción</td>
</tr>
<tr>
<td>GET</td>
<td>/users/</td>
<td>Listar usuarios</td>
</tr>
<tr>
<td>POST</td>
<td>/users/</td>
<td>Crear usuario</td>
</tr>
<tr>
<td>GET</td>
<td>/users/{id}/</td>
<td>Ver usuario</td>
</tr>
<tr>
<td>PUT</td>
<td>/users/{id}/</td>
<td>Actualizar completo</td>
</tr>
<tr>
<td>PATCH</td>
<td>/users/{id}/</td>
<td>Actualizar parcial</td>
</tr>
<tr>
<td>DELETE</td>
<td>/users/{id}/</td>
<td>Eliminar</td>
</tr>
</table>


## Estructura de carpetas django-drf-api-patterns

~~~
django-drf-api-patterns/
├── backend/  (django proyecto)
├── frontend/ (no utilizado)
├── venv/
~~~

### ViewSets + Routers	CRUD completo con mínimo código
http://127.0.0.1:8000/api_ModelViewSet/users/

### GenericAPIView + Mixins
http://127.0.0.1:8000/api/users/


CRUD completo (pequeño o grande)
→ ModelViewSet

CRUD parcial (solo algunas operaciones)
→ GenericAPIView + Mixins

Endpoint con lógica específica / no-CRUD
→ APIView



# Detalle

### Nivel 1:  Hay tres formas principales de generar APIs en Django:

### 1. Django REST Framework (DRF) ⭐ La más usada en producción

La librería más popular y robusta para construir APIs REST en Django. Ofrece serializers, viewsets, autenticación, permisos, paginación y browsable API (interfaz web para probar endpoints). Es la opción estándar de la industria.


	pip install djangorestframework


###  2. Django Ninja

Alternativa moderna basada en type hints de Python (similar a FastAPI). Genera documentación automática con OpenAPI/Swagger. Más rápida y con menos código boilerplate que DRF.


	pip install django-ninja


###  3. GraphQL con Graphene-Django

Para APIs GraphQL en lugar de REST. Permite al cliente pedir exactamente los datos que necesita, evitando over-fetching o under-fetching. Ideal cuando hay múltiples clientes con necesidades distintas.

	pip install graphene-django


### ¿Cuál se usa más en producción?

* Django REST Framework (DRF) domina ampliamente en producción por varias razones: tiene una comunidad enorme, documentación extensa, soporte maduro, integración con JWT/OAuth, y prácticamente cualquier empresa que use Django para APIs lo tiene instalado. Es casi un estándar de facto.
* Django Ninja está creciendo rápido y es preferido en proyectos nuevos donde se valora la velocidad y el uso de type hints modernos.
* Graphene queda para casos específicos donde GraphQL es una necesidad real del proyecto.




<!-- 
This repository demonstrates three common API design patterns:

1. GenericAPIView for small APIs
2. ViewSet for large CRUD APIs
3. APIView for special endpoints

Each example uses the same User model for comparison.


	django-drf-api-patterns/
	├── backend/  (solo contiene carpeta config)
	│	├── config/  (proyecto django)
	│   		├── config/          # settings, urls
	│   		├── users_generic/
	│   		├── users_viewset/
	│   		├── users_special/
	│   		├── manage.py
	│   		├── requirements.txt
	│   		└── db.sqlite3
	│
	├── venv/                # local, NO se sube
	├── .gitignore
	└── README.md

--> 