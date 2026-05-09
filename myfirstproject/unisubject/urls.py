from django.urls import path,include
from . import views
from django.contrib.auth import views as auth_views


urlpatterns = [
    path('',views.index,name='index'),
    path('add/',views.add,name='add_subject'),
    path('<int:id>/update/',views.update,name='update_subject'),
    path('<int:id>/delete/',views.delete,name='delete_subject'),
    path('login/', auth_views.LoginView.as_view(), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
]