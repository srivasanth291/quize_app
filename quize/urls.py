from django.urls import path
from . import views

urlpatterns = [
    path('',views.quize_list,name='quize_list'),
    path('<int:id>/',views.quize_detail,name="quize_detail"),
    path('start/<int:id>/',views.quize_start,name="quize_start"),

]