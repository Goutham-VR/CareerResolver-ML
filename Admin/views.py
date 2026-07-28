from django.shortcuts import render,redirect
from Guest.models import *
from Mentor.models import *
from User.models import *
from Admin.models import *
# Create your views here.

def Dashboard(request):
    u = tbl_user.objects.count()
    m = tbl_mentor.objects.count()
    p = tbl_place.objects.count()
    d = tbl_district.objects.count()

    m1=tbl_mentor.objects.filter(mentor_status="Pending").count()
    m2=tbl_mentor.objects.filter(mentor_status="1").count()

    u1=tbl_user.objects.filter(user_status="Pending").count()
    u2=tbl_user.objects.filter(user_status="1").count()
    mentorlist=tbl_mentor.objects.all()
    userlist=tbl_user.objects.all()
    return render(request, "Admin/Dashboard.html", {"u": u, "m": m, "p": p, "d": d,"m1":m1,"m2":m2,"u1":u1,"u2":u2,"mentorlist":mentorlist,"userlist":userlist})

def District(request):
    districtdata = tbl_district.objects.all()
    if request.method == "POST":
        district_name = request.POST.get("district_name")
        if tbl_district.objects.filter(district_name=district_name).exists():
            return render(request, "Admin/District.html", {"message": "District already exists"})
        else:
            tbl_district.objects.create(district_name=district_name)
            return render(request,"Admin/District.html", {"message": "District added successfully."})
    else:
        return render(request, "Admin/District.html", {"districts": districtdata})

def DeleteDistrict(request, district_id):
    district = tbl_district.objects.get(district_id=district_id)
    district.delete()
    return redirect("Admin:District")

def Place(request):
    placedata = tbl_place.objects.all()
    districts = tbl_district.objects.all()
    if request.method == "POST":
        place_name = request.POST.get("place_name")
        district = tbl_district.objects.get(id=request.POST.get("district"))
        if tbl_place.objects.filter(place_name=place_name, district=district).exists():
            return render(request, "Admin/Place.html", {"message": "Place already exists"})
        else:
            tbl_place.objects.create(place_name=place_name, district=district)
            return render(request,"Admin/Place.html", {"message": "Place added successfully."})
    else:
        return render(request, "Admin/Place.html", {"places": placedata, "districts": districts})

def deletePlace(request, id):
    tbl_place.objects.get(id=id).delete()
    return redirect("Admin:Place")

def deleteDistrict(request, id):
    tbl_district.objects.get(id=id).delete()
    return redirect("Admin:District")

def admin(request):
    if "aid" not in request.session:
        return redirect("Guest:Login")
    admin = tbl_admin.objects.all()
    if request.method=="POST":
        name=request.POST.get("txt_nme")
        email=request.POST.get("txt_eml")
        password=request.POST.get("txt_password")
        tbl_admin.objects.create(admin_name=name,admin_email=email,admin_password=password)
        return redirect("Admin:Register")
    else:
        return render(request,"Admin/Admin_Registration.html",{'admin':admin})

def AddMentor(request):
    if request.method == "POST":
        name = request.POST.get("txt_name")
        email = request.POST.get("mentor_email")
        password = request.POST.get("txt_password")
        experience = request.POST.get("mentor_experience")
        specialization = request.POST.get("mentor_specialization")
        if tbl_mentor.objects.filter(mentor_email=email).exists():
            return render(request, "Admin/Mentor.html", {"message": "Email already exists"})
        else:
            tbl_mentor.objects.create(mentor_name=name, mentor_email=email, mentor_password=password, mentor_experience=experience, mentor_specialization=specialization)
            return render(request,"Admin/Mentor.html", {"message": "Mentor added successfully."})
    else:
        return render(request, "Admin/Mentor.html")

def ManageMentors(request):
    mentors = tbl_mentor.objects.all()
    return render(request, "Admin/ManageMentors.html", {"mentors": mentors})

def blockMentor(request, id):
    mentor = tbl_mentor.objects.get(id=id)
    mentor.mentor_status = "1"
    mentor.save()
    return redirect("Admin:ManageMentors")

def unblockMentor(request, id):
    mentor = tbl_mentor.objects.get(id=id)
    mentor.mentor_status = "0"
    mentor.save()
    return redirect("Admin:ManageMentors")

def ManageUsers(request):
    users = tbl_user.objects.all()
    return render(request, "Admin/UserList.html", {"users": users})

def blockUser(request, id):
    user = tbl_user.objects.get(id=id)
    user.user_status = "1"
    user.save()
    return redirect("Admin:ManageUsers")

def unblockUser(request, id):
    user = tbl_user.objects.get(id=id)
    user.user_status = "0"
    user.save()
    return redirect("Admin:ManageUsers")

def Logout(request):
    return redirect('Guest:Login')

def add_career(request):
    careers = tbl_career.objects.all()
    if request.method == "POST":
        career_title = request.POST.get("career_title")
        career_domain = request.POST.get("career_domain")
        career_description = request.POST.get("career_description")
        career_salary_min = request.POST.get("career_salary_min")
        career_salary_max = request.POST.get("career_salary_max")
        tbl_career.objects.create(career_title=career_title, career_domain=career_domain, career_description=career_description, career_salary_min=career_salary_min, career_salary_max=career_salary_max)
        return redirect("Admin:add_career")
    else:
        return render(request, "Admin/add_career.html", {"careers": careers})

def deleteCareer(request, id):
    tbl_career.objects.get(id=id).delete()
    return redirect("Admin:add_career")