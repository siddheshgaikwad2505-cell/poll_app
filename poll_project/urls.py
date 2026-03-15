from django.contrib import admin
from django.urls import path
from pollapp.views import home, create, vote, result, delete

urlpatterns = [
    path('admin/', admin.site.urls),
    path("", home, name ="home"),
    path("create", create, name ="create"),
    path("vote/<int:i>", vote, name ="vote"),
    path("result/<int:i>", result, name ="result"),
    path("delete/<int:i>", delete, name="delete"),
]
