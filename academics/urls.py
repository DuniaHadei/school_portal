from django.urls import path
from .views import home, login_view, logout_view, dashboard_view, timetable_view

urlpatterns = [
    path('', home, name='home'),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    path('dashboard/', dashboard_view, name='dashboard'),
    path('timetable/', timetable_view, name='timetable'),
]
