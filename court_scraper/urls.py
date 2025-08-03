from django.urls import path
from . import views

urlpatterns = [
    path('scrape/', views.scrape_court_data, name='scrape_court_data'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('add/', views.add_case, name='add_case'),
    path('edit/<int:case_id>/', views.edit_case, name='edit_case'),     
    path('delete/<int:case_id>/', views.delete_case, name='delete_case'), 
]
