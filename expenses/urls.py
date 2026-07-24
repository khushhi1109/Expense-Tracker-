from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('add-expense/', views.add_expense, name='add_expense'),
    path('expenses/',views.expense_list, name='expense_list'),
    path('delete/<int:id>/', views.delete_expense, name='delete_expense'),
    path('edit/<int:id>/', views.edit_expense, name='edit_expense'),
]