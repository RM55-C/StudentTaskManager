from django.urls import path
from django.contrib.auth import views as auth_views
from . import views


urlpatterns = [

    path(
        'login/',
        auth_views.LoginView.as_view(
            template_name='tasks/login.html'
        ),
        name='login'
    ),

    path(
        'logout/',
        auth_views.LogoutView.as_view(),
        name='logout'
    ),

    path(
        'register/',
        views.register,
        name='register'
    ),

    path(
        '',
        views.dashboard,
        name='dashboard'
    ),

    path(
        'add/',
        views.add_task,
        name='add_task'
    ),

    path(
        'complete/<int:task_id>/',
        views.complete_task,
        name='complete_task'
    ),

    path(
        'delete/<int:task_id>/',
        views.delete_task,
        name='delete_task'
    ),

    path(
        'edit/<int:task_id>/',
        views.edit_task,
        name='edit_task'
    ),

    path(
        'profile/',
        views.profile,
        name='profile'
    ),
]