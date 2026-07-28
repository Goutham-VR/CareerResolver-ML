
from django.urls import path
from Admin import views

app_name = "Admin"

urlpatterns = [
    path('Dashboard/', views.Dashboard, name="Dashboard"),
    path('AddMentor/', views.AddMentor, name="AddMentor"),
    path('ManageMentors/', views.ManageMentors, name="ManageMentors"),
    path('blockMentor/<int:id>/', views.blockMentor, name="blockMentor"),
    path('unblockMentor/<int:id>/', views.unblockMentor, name="unblockMentor"),
    path('ManageUsers/', views.ManageUsers, name="ManageUsers"),
    path('District/', views.District, name="District"),
    path('Place/', views.Place, name="Place"),
    path('admin/', views.admin, name="admin"),
    path('Logout/', views.Logout, name="Logout"),
    path('blockUser/<int:id>/', views.blockUser, name="blockUser"),
    path('unblockUser/<int:id>/', views.unblockUser, name="unblockUser"),
    path('deletePlace/<int:id>/', views.deletePlace, name="deletePlace"),
    path('deleteDistrict/<int:id>/', views.deleteDistrict, name="deleteDistrict"),
    path('add_career/', views.add_career, name="add_career"),
    path('deleteCareer/<int:id>/', views.deleteCareer, name="deleteCareer"),
]