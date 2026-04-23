from django.contrib import admin
from django.urls import path, include # "include" бар екеніне көз жеткіз

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('main.urls')), # Барлық жұмыс "main" ішінде болғандықтан, осы жол маңызды
]