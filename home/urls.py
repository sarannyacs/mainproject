from django.urls import path
from . import views
from django.contrib.auth.decorators import login_required
from .views import student_submit_idea




urlpatterns = [

    # -------------------------
    # LOGIN & HOME
    # -------------------------
    path('', views.index, name='index'),
    path('login/', views.login_view, name='login_view'),
    path('logout/', views.logout_view, name='logout_view'),
    path('admin_home/', views.admin_home, name='admin_home'),
    path('student_home/', views.student_home, name='student_home'),
    path('register/', views.reg_view, name='reg_view'),

    # -------------------------
    # STUDENT — Suggestion
    # -------------------------
    # path('submit_suggestion/', views.submit_suggestion, name='submit_suggestion'),
    path('view_suggestions/', views.view_suggestions, name='view_suggestions'),
    path('vote/<int:sug_id>/', views.vote, name='vote'),
    path('my_suggestions/', views.my_suggestions, name='my_suggestions'),
    path('suggestion_manage/', views.suggestion_manage, name='suggestion_manage'),

    # -------------------------
    # ADMIN — Update Status
    # -------------------------
    path('update_status/<int:sug_id>/<str:status>/', views.update_status, name='update_status'),

    # -------------------------
    # LEADERBOARD
    # -------------------------
    path('leaderboard/', views.leaderboard, name='leaderboard'),
    path('leaderboard_admin/', views.leaderboard_admin, name='leaderboard_admin'),
    path('announcement/', views.announcement, name='announcement'),
    path('announcement_admin/', views.announcement_admin, name='announcement_admin'),
    path('add_announcement/', views.add_announcement, name='add_announcement'),
    path('edit_announcement/<int:id>/', views.edit_announcement, name='edit_announcement'),
    path('delete_announcement/<int:id>/', views.delete_announcement, name='delete_announcement'),
    path('suggestion_manage/', views.suggestion_manage, name='suggestion_manage'),
    path('suggestion_update_status/<int:id>/', views.suggestion_update_status, name='suggestion_update_status'),
    path('suggestion_delete/<int:id>/', views.suggestion_delete, name='suggestion_delete'),
    path('suggestion/add/', views.student_add_suggestion, name='add_suggestion'),
    path('vote/<int:id>/', views.vote_suggestion, name='vote_suggestion'),
    path('submit-idea/', views.student_submit_idea, name='student_submit_idea'),
    path('view-ideas/', views.student_view_ideas, name='student_view_ideas'),
    path('my-ideas/', views.my_ideas, name='my_ideas'),

    # path('student_submit_idea/', login_required(student_submit_idea, login_url='/login/'), name='student_submit_idea'),
    path('idea/<int:id>/', views.suggestion_detail, name='suggestion_detail')


   
   

    

]



   

   



