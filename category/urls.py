from django.urls import path,include
from . import views

urlpatterns = [
    path('',views.categoy_form,name='category')
]