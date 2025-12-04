from django.urls import path
from usuarios.views import RegistroView, PerfilView
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from rest_framework import routers
from .views import SucursalViewSet, ProveedorViewSet, ProductoViewSet
urlpatterns = [
    path('admin/', admin.site.urls),

    # JWT (obtener y refrescar tokens)
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    # Endpoints de usuarios
    path('api/registro/', RegistroView.as_view(), name='registro'),
    path('api/perfil/', PerfilView.as_view(), name='perfil'),

    # … aquí pueden seguir el resto de tus rutas

router = routers.DefaultRouter()
router.register(r'sucursales', SucursalViewSet)
router.register(r'proveedores', ProveedorViewSet)
router.register(r'productos', ProductoViewSet)
router.register(r'stocks', StockViewSet)
urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/registro/', RegistroView.as_view(), name='registro'),
    path('api/perfil/', PerfilView.as_view(), name='perfil'),

    # Rutas CRUD automáticamente generadas
    path('api/', include(router.urls)),
]
