
from django.contrib import admin
from django.urls import path

urlpatterns = [
    path('admin/', admin.site.urls),

path('home/', views.home),

path('contact/', views.contact),

path('about/', views.about),

path('sevices/', views.services),

]
