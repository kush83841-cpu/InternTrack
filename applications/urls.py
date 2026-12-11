from django.urls import path

from . import views


app_name = 'applications'

urlpatterns = [
    path('', views.my_applications, name='my_applications'),
    path(
        'save/<int:internship_id>/',
        views.toggle_save,
        name='toggle_save',
    ),
    path(
        'track/<int:internship_id>/',
        views.start_tracking,
        name='start_tracking',
    ),
    path('<int:pk>/edit/', views.update_application, name='update'),
    path('<int:pk>/delete/', views.delete_application, name='delete'),
]