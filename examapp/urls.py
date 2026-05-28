from django.urls import path

from . import views


urlpatterns = [

    # =====================================================
    # HOME PAGE
    # =====================================================

    path(
        '',
        views.HomePage,
        name='home'
    ),

    # =====================================================
    # STUDENT
    # =====================================================

    path(
        'student/register/',
        views.StudentRegister,
        name='student_register'
    ),

    path(
        'student/login/',
        views.StudentLogin,
        name='student_login'
    ),

    path(
        'student/dashboard/',
        views.StudentDashboard,
        name='student_dashboard'
    ),

    # =====================================================
    # TEACHER
    # =====================================================

    path(
        'teacher/register/',
        views.TeacherRegister,
        name='teacher_register'
    ),

    path(
        'teacher/login/',
        views.TeacherLogin,
        name='teacher_login'
    ),

    path(
        'teacher/dashboard/',
        views.TeacherDashboard,
        name='teacher_dashboard'
    ),

    # =====================================================
    # CREATE SUBJECT
    # =====================================================

    path(
        'create-subject/',
        views.create_subject,
        name='create_subject'
    ),

    path(
        'start-test/<int:id>/',
        views.start_test,
        name='start_test'),

    path(
        'submit-test/<int:id>/',
        views.submit_test,
        name='submit_test'),

    path(
    'result-history/',
    views.result_history,
    name='result_history'
),


path(
    'view-questions/',
    views.view_questions,
    name='view_questions'
),

path(
    'create-question/',
    views.create_question,
    name='create_question'
),

path(
    'edit-question/<int:id>/',
    views.edit_question,
    name='edit_question'
),

path(
    'delete-question/<int:id>/',
    views.delete_question,
    name='delete_question'
),

path(
    'logout/',
    views.Logout,
    name='logout'
),
]
   

