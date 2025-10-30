from django.urls import path
from . import views
app_name = "app" 
urlpatterns = [
    path('', views.landing_page, name='landing_page'),
    path('faculty_login/', views.faculty_login, name='faculty_login'),
    path('student_login/', views.student_login, name='student_login'),
    path('home/', views.demo, name='demo'),
    path('student_registration/', views.student_registration, name='student_registration'),
    path('teacher_registration/', views.teacher_registration, name='teacher_registration'),
    path('student-list/', views.student_list, name='student_list'),
    path("students/edit/<int:student_id>/", views.edit_student, name="edit_student"),
    path("students/delete/<int:student_id>/", views.delete_student, name="delete_student"),
    path('teacher-list/', views.teacher_list, name='teacher_list'),
    path("teachers/edit/<int:teacher_id>/", views.edit_teacher, name="edit_teacher"),
    path("teachers/delete/<int:teacher_id>/", views.delete_teacher, name="delete_teacher"),
    path('feedback-list/', views.feedback_list, name='feedback_list'),
    path('feedback/', views.feedback_page, name='feedback_page'),
    path('success/', views.success, name='success'),
    # path('export-pdf/', views.export_teacher_scores_pdf, name='export_teacher_scores_pdf'),
    path('reset-all-feedback/', views.reset_all_feedback, name='reset_all_feedback'),
    path('teacher-avg-report/', views.teacher_avg_report, name='teacher_avg_report'),
    
    # urls.py

 ]