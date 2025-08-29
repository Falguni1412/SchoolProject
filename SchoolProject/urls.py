
from django.contrib import admin
from django.urls import path
# from django.conf.urls import url
from StudentApp import views

urlpatterns = [
    path('', views.home),
    path('student', views.studentApi),
    path('student/<int:id>', views.studentApi),
    path('admin/', admin.site.urls),
]