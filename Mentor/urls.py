
from sys import path
from django.urls import path
from Mentor import views
app_name = "Mentor"

urlpatterns = [

    path('home/', views.mentor_dashboard, name="HomePage"),
    path('profile/', views.mentor_profile, name="mentor_profile"),
    path('edit-profile/', views.edit_profile, name="edit_profile"),
    path('change-password/', views.change_password, name="change_password"),

    path('update-request/<int:rid>/<str:status>/', views.update_request_status, name="update_request_status"),
    path('career-list/', views.career_list, name="career_list"),
    path('career-roadmap/<int:id>/', views.career_roadmap, name="career_roadmap"),

    path('users/', views.UserList, name="UserList"),
    path('Logout/', views.Logout, name="Logout"),

    path('view-request/', views.view_request, name="view_request"),
    path('reply-request/<int:rid>/', views.reply_request, name="reply_request"),
]