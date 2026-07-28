from django.shortcuts import render,redirect,get_object_or_404
from Guest.models import *
from Admin.models import *
from django.contrib import messages
from User.models import *

# Create your views here.
def mentor_dashboard(request):
    mid = request.session.get("mid")
    mentor = tbl_mentor.objects.get(id=mid)

    requests = tbl_mentorship_request.objects.filter(mentor_id=mentor)

    return render(request, "Mentor/Homepage.html", {"requests": requests})

# ---------------- PROFILE VIEW ----------------
def mentor_profile(request):
    mentor = tbl_mentor.objects.get(id=request.session['mid'])
    return render(request, "Mentor/profile.html", {"mentor": mentor})


# ---------------- EDIT PROFILE ----------------
def edit_profile(request):
    mentor = tbl_mentor.objects.get(id=request.session['mid'])

    if request.method == "POST":
        mentor.mentor_name = request.POST.get("name")
        mentor.mentor_email = request.POST.get("email")
        mentor.mentor_experience = request.POST.get("experience")
        mentor.mentor_specialization = request.POST.get("specialization")
        mentor.save()
        messages.success(request, "Profile Updated Successfully")
        return redirect("Mentor:mentor_profile")

    return render(request, "Mentor/edit_profile.html", {"mentor": mentor})

def Logout(request):
    return redirect('Guest:Login')

# ---------------- CHANGE PASSWORD ----------------
def change_password(request):
    mentor = tbl_mentor.objects.get(id=request.session['mid'])

    if request.method == "POST":
        old = request.POST.get("old_password")
        new = request.POST.get("new_password")
        confirm = request.POST.get("confirm_password")

        if mentor.mentor_password == old:
            if new == confirm:
                mentor.mentor_password = new
                mentor.save()
                messages.success(request, "Password Changed Successfully")
                return redirect("Mentor:mentor_profile")
            else:
                messages.error(request, "New Passwords Do Not Match")
        else:
            messages.error(request, "Old Password Incorrect")

    return render(request, "Mentor/change_password.html")

def update_request_status(request, rid, status):
    req = tbl_mentorship_request.objects.get(id=rid)
    req.request_status = status
    req.save()

    return redirect("Mentor:mentor_dashboard")

# Career List (Mentor Side)
def career_list(request):
    careers = tbl_career.objects.all()
    return render(request, "Mentor/career_list.html", {"careers": careers})

def career_roadmap(request, id):
    career = get_object_or_404(tbl_career, id=id)
    return render(request, "Mentor/career_roadmap.html", {"career": career})

def UserList(request):
    data=tbl_user.objects.all()
    return render(request, "Mentor/UserList.html",{'data':data})

def view_request(request):
    data=tbl_mentorship_request.objects.filter(mentor_id=request.session['mid'])
    return render(request, "Mentor/view_request.html",{'data':data})

def reply_request(request, rid):
    req = tbl_mentorship_request.objects.get(id=rid)

    if request.method == "POST":
        reply = request.POST.get("reply")
        req.request_reply = reply
        req.request_status = "Approved"
        req.save()
        messages.success(request, "Reply Sent!")
        return redirect("Mentor:view_request")

    return render(request, "Mentor/reply_request.html", {"req": req})