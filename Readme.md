## Los 4 métodos para crear APIs en Django

### 1. Function-Based Views (FBV) con @api_view
Es el enfoque más básico. Defines funciones normales de Python decoradas con @api_view indicando qué métodos HTTP acepta.


~~~python
@api_view(["GET", "POST"])
def producto_list(request):
    if request.method == "GET":
        ...
    elif request.method == "POST":
        ...
~~~


### 2. Class-Based Views con APIView
Organiza los métodos HTTP como métodos de una clase (get, post, put, delete). Permite aplicar permisos y autenticación a nivel de clase con atributos como permission_classes.

~~~python
class ProductoListAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request): ...
    def post(self, request): ...
~~~

**Úsalo cuando:** necesitas organización orientada a objetos, quieres reutilizar lógica mediante herencia, o tienes endpoints que mezclan múltiples acciones no estándar. Tiene más estructura que FBV pero sigue siendo bastante explícito.


### 3. Mixins + GenericAPIView

DRF provee mixins que ya implementan las operaciones CRUD. Solo los combinas con GenericAPIView y defines el modelo y serializer. Cada mixin aporta un comportamiento: ListModelMixin, CreateModelMixin, RetrieveModelMixin, etc.

~~~python
class ProductoListView(ListModelMixin, CreateModelMixin, GenericAPIView):
    queryset = Producto.objects.all()
    serializer_class = ProductoSerializer

    def get(self, request): return self.list(request)
    def post(self, request): return self.create(request)
~~~

**Úsalo cuando:** quieres CRUD estándar pero solo para algunas operaciones (por ejemplo, listar y crear pero no eliminar). Te da control granular sobre qué operaciones expones sin escribir la lógica desde cero.


### 4. ViewSets + Router

El nivel más alto de abstracción. Un ViewSet agrupa toda la lógica CRUD en una sola clase, y un Router genera las URLs automáticamente. Con ModelViewSet obtienes los 5 endpoints CRUD completos sin escribir casi nada.

~~~python
class ProductoViewSet(ModelViewSet):
    queryset = Producto.objects.all()
    serializer_class = ProductoSerializer

# En urls.py:
router = DefaultRouter()
router.register("productos", ProductoViewSet)
~~~

**Esto genera automáticamente:** GET /productos/, POST /productos/, GET /productos/{id}/, PUT /productos/{id}/, PATCH /productos/{id}/, DELETE /productos/{id}/.

**Úsalo cuando:** necesitas un CRUD completo estándar y quieres el mínimo de código posible. Es el más productivo pero el menos flexible.



### ¿Cuál elegir?

La decisión depende principalmente de dos factores: cuánto control necesitas y cuánto código quieres escribir.
En proyectos reales lo más común es mezclar enfoques: usar ModelViewSet para los recursos CRUD estándar (usuarios, productos, categorías) y caer a APIView o FBV para endpoints especiales como /login, /exportar-excel, o cualquier acción que no encaje en el patrón list/create/retrieve/update/destroy.


El camino de aprendizaje recomendado es ir de FBV → APIView → Mixins → ViewSets, ya que cada nivel construye sobre el anterior y entenderlos de abajo hacia arriba te permite saber exactamente qué hace cada abstracción.


¿Qué usar en producción?
La respuesta corta es: ViewSets para la mayoría de recursos, APIView para los casos especiales.

La regla práctica
Si el endpoint es CRUD estándar → ModelViewSet


Recursos como usuarios, productos, órdenes, categorías. **Son el 70-80% de una API típica** y no tiene sentido escribir código repetitivo para ellos.
Si el endpoint tiene lógica de negocio específica → APIView
Cosas como **/login, /cambiar-password, /generar-reporte, /procesar-pago**. Aquí la abstracción de ViewSet estorba más de lo que ayuda.




### La combinación más común en proyectos reales
python

~~~python
# ViewSet para CRUD estándar
class ProductoViewSet(ModelViewSet):
    queryset = Producto.objects.all()
    serializer_class = ProductoSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [SearchFilter, OrderingFilter]

# APIView para lógica específica
class ProcesarPagoAPIView(APIView):
    def post(self, request):
        # lógica compleja de pago, validaciones, llamadas externas...

~~~




### Resumen concreto
Si estuvieras arrancando un proyecto en producción hoy, la estructura recomendada sería usar ModelViewSet como base, sobreescribir solo lo que necesitas cambiar (por ejemplo get_queryset para filtrar por usuario, o perform_create para asignar el owner automáticamente), y reservar APIView para los endpoints que tienen lógica que no encaja en el modelo CRUD. Los FBV y los Mixins en producción son menos frecuentes: los FBV quedan para scripts o utilidades internas, y los Mixins son útiles solo cuando quieres un ViewSet que exponga algunas operaciones pero no todas (por ejemplo, solo lectura).