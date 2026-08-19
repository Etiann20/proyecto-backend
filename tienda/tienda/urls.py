from django.contrib import admin
from django.urls import path

urlpatterns = [
    path('admin/', admin.site.urls),
]

# tienda/urls.py
from django.contrib import admin
from django.urls import path
from productos.views import inicio
urlpatterns = [
 path('admin/', admin.site.urls),
 path('', inicio),
]

# tienda/urls.py
from django.contrib import admin
from django.urls import path
from productos.views import inicio, acerca

urlpatterns = [
 path('admin/', admin.site.urls),
 path('', inicio),
 path('acerca/', acerca),
]

from django.contrib import admin
from django.urls import include, path
urlpatterns = [
 path('admin/', admin.site.urls),
 path('productos/', include('productos.urls')),
]