from django.urls import path
from . import views
from .views import TaskApiView

urlpatterns = [
    path('', views.task_list, name='task_list'),
    path('task/new/', views.task_create, name='task_create'),
    path('task/<int:pk>/edit/', views.task_update, name='task_update'),
    path('task/<int:pk>/delete/', views.task_delete, name='task_delete'),
]

urlpatterns = [
    # tus urls existentes...
    path("api/tasks/", TaskApiView.as_view(), name="tasks_api"),
]