from django.shortcuts import redirect, render
from django.http import HttpResponse, JsonResponse
from Admin.models import *
from Guest.models import *
from Mentor.models import *
from User.models import *
import google.generativeai as genai
import json, re

def index(request):
    userdata=tbl_user.objects.all().count()
    mentordata=tbl_mentor.objects.all().count()
    return render(request, "Guest/index.html",{'userdata':userdata,'mentordata':mentordata})

genai.configure(api_key="")

def Signup(request):
    districtdata = tbl_district.objects.all()
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        password = request.POST.get("password")
        photo = request.FILES.get("file")
        user_academic = request.POST.get('accademicdetails')
        placeid = tbl_place.objects.get(id=request.POST.get('place'))

        if tbl_user.objects.filter(user_email=email).exists():
            return render(request, "Guest/Signup.html", {"message": "Email already exists"})
        
        try:
            # 🔥 Gemini Prompt (Basic Recommendation)
            prompt = f"""
            You are a career advisor.

            Based on the academic background: {user_academic}

            Suggest 5 suitable careers in JSON format ONLY:

            [
              {{
                "career": "",
                "reason": "",
                "skills": [],
                "salary_min": "",
                "salary_max": ""
              }}
            ]

            Rules:
            - Keep it simple (for beginners)
            - Focus on Indian job market
            - Output only JSON
            """

            model = genai.GenerativeModel("gemini-2.5-flash")
            response = model.generate_content(prompt)

            # Extract JSON safely
            match = re.search(r'\[.*\]', response.text, re.DOTALL)

            if match:
                try:
                    career_data = json.loads(match.group())
                except:
                    career_data = []
            else:
                career_data = []

        except Exception as e:
            print("Gemini Error:", e)
            career_data = []

        tbl_user.objects.create(
            user_name=name,
            user_email=email,
            user_password=password,
            user_academic=user_academic,
            user_photo=photo,
            user_recommended_career=career_data,
            place=placeid
        )

        return render(request, "Guest/Signup.html", {
            "message": "Signup successful. Please login.",
            'district':districtdata
        })

    else:
        return render(request, "Guest/Signup.html",{'district':districtdata})

def Login(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")
        usercount = tbl_user.objects.filter(user_email=email, user_password=password).count()
        mentorcount = tbl_mentor.objects.filter(mentor_email=email, mentor_password=password).count()
        admincount = tbl_admin.objects.filter(admin_email=email, admin_password=password).count()
        if usercount > 0:
            userdata = tbl_user.objects.get(user_email=email, user_password=password)
            request.session["uid"] = userdata.id
            return redirect("User:HomePage")
        elif mentorcount > 0:
            mentordata = tbl_mentor.objects.get(mentor_email=email, mentor_password=password)
            request.session["mid"] = mentordata.id
            return redirect("Mentor:HomePage")
        elif admincount > 0:
            admindata = tbl_admin.objects.get(admin_email=email, admin_password=password)
            request.session["aid"] = admindata.id
            return redirect("Admin:Dashboard")
        else:
            return render(request, "Guest/Login.html", {"message": "Invalid email or password"})
    else:
        return render(request, "Guest/Login.html")


def ajaxplace(request):
    place=tbl_place.objects.filter(district=request.GET.get("did"))
    return render(request,'Guest/AjaxPlace.html',{'place':place}) 
