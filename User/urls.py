
from django.urls import path
from User import views

app_name = "User"

urlpatterns = [

    path('home/', views.HomePage, name="HomePage"),

    # Profile
    path('profile/', views.user_profile, name="user_profile"),
    path('edit-profile/', views.edit_profile, name="edit_profile"),
    path('update-password/', views.update_password, name="update_password"),

    # Career Assessment
    path('career-assessment/', views.career_assessment, name="career_assessment"),
    path('assessment-result/', views.assessment_result, name="assessment_result"),

    # Recommendations
    path('career-recommendations/', views.career_recommendations, name="career_recommendations"),

    # Mentors
    path('mentors/', views.MentorList, name="MentorList"),
    path('Logout/', views.Logout, name="Logout"),
    path('request-mentorship/<int:mentor_id>/', views.request_mentorship, name="request_mentorship"),
    path('myrequests/', views.myrequests, name="myrequests"),
    path('career-list/', views.career_list, name="career_list"),
    path('career-roadmap/<int:id>/', views.career_roadmap, name="career_roadmap"),
]