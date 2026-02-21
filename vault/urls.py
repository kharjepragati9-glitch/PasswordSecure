from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('passwords/', views.passwords, name='passwords'),
    path('add_password/', views.add_password, name='add_password'),
    path('setup_master_password/', views.setup_master_password, name='setup_master_password'),
    path('change_master_password/', views.change_master_password, name='change_master_password'),
    path('clear_master_verification/', views.clear_master_verification, name='clear_master_verification'),
    path('verify_master_password/', views.verify_master_password, name='verify_master_password'),
    path('view_password/<int:password_id>/', views.view_password, name='view_password'),
    path('delete_password/<int:password_id>/', views.delete_password, name='delete_password'),
    path('notes/', views.notes, name='notes'),
    path('add_note/', views.add_note, name='add_note'),
    path('view_note/<int:note_id>/', views.view_note, name='view_note'),
    path('edit_note/<int:note_id>/', views.edit_note, name='edit_note'),
    path('delete_note/<int:note_id>/', views.delete_note, name='delete_note'),
    
    # New features
    path('api/generate-password/', views.generate_password_api, name='generate_password_api'),
    path('api/check-strength/', views.check_strength_api, name='check_strength_api'),
    path('api/check-breach/', views.check_breach_api, name='check_breach_api'),
    path('security-dashboard/', views.security_dashboard, name='security_dashboard'),
    path('export/passwords/', views.export_passwords_csv, name='export_passwords_csv'),
    path('export/notes/', views.export_notes_csv, name='export_notes_csv'),
    path('password-history/<int:password_id>/', views.password_history_view, name='password_history'),
    path('toggle-favorite/<int:password_id>/', views.toggle_favorite, name='toggle_favorite'),
    path('bulk-breach-check/', views.bulk_breach_check, name='bulk_breach_check'),
]
