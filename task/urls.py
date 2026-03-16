from django.urls import path,include
from . import views

urlpatterns = [
    path('',views.task_form,name='task'),
    path('edit/<int:id>/', views.Edit,name='edit'),
    path('delete/<int:id>/',views.Delete,name='delete'),
]