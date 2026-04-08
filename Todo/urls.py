from django.urls import path

from .views import TaskListView,DeleteTaskView,CompleteTaskView,UpdateTask


urlpatterns = [
    path('',TaskListView.as_view(),name='index'),
    path('delete/<int:id>/',DeleteTaskView.as_view(),name='delete'),
    path('complete/<int:id>/', CompleteTaskView.as_view(), name='complete'),
    path('edit/<int:id>/', UpdateTask.as_view(), name='edit'),
]