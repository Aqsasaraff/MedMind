from django.urls import path
from . import views

urlpatterns = [
    path('', views.base, name='base'),
    path('add_medicines/',views.add_medicines,name='add_medicines'),
    path('all_medicines/',views.all_medicines,name='all_medicines'),
    path('delete/<int:id>/', views.delete_medicine, name='delete_medicine'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path("medicine-confirm/<int:medicine_id>/<str:dose_time>/",views.medicine_confirm,name="medicine_confirm"),
    path("medicine-taken/<int:medicine_id>/<str:dose_time>/",views.medicine_taken,name="medicine_taken"),
]
