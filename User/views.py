from django.shortcuts import render,redirect
import joblib
import numpy as np
from Admin.models import *
from User.models import *
from Mentor.models import *
from Guest.models import *
from .models import *
import os
from django.conf import settings

import google.generativeai as genai
from django.shortcuts import render
import json
from .models import tbl_assessment, tbl_user

# Load Model Once
model_path = os.path.join(settings.BASE_DIR, "ml_model", "career_model.pkl")
scaler_path = os.path.join(settings.BASE_DIR, "ml_model", "scaler.pkl")

model = joblib.load(model_path)
scaler = joblib.load(scaler_path)


def HomePage(request):
    if "uid" not in request.session:
        return redirect("Guest:Login")

    user_id = request.session["uid"]
    user = tbl_user.objects.get(id=user_id)

    # Order by latest first
    assessments = tbl_assessment.objects.filter(user_id=user).order_by('-assessment_date')

    # Get latest assessment safely
    latest_assessment = assessments.first()

    data = None 
    if latest_assessment:
        data = latest_assessment.assessment_result

    return render(request, "User/HomePage.html", {
            "user": user,
            "assessments": assessments,
            "latest_assessment": latest_assessment,
            "data": data
        })

def user_profile(request):
    assessmentcount = tbl_assessment.objects.filter(user_id=request.session.get("uid")).count()
    recommendations_count = tbl_mentorship_request.objects.filter(user_id=request.session.get("uid")).count()
    uid = request.session.get("uid")
    user = tbl_user.objects.get(id=uid)
    return render(request, "User/profile.html", {"user": user, "assessmentcount": assessmentcount, "recommendations_count": recommendations_count})

def edit_profile(request):
    user = tbl_user.objects.get(id=request.session.get("uid"))

    if request.method == "POST":
        user.user_name = request.POST.get("name")
        user.user_email = request.POST.get("email")
        user.user_academic = request.POST.get("academic")
        user.save()
        return render(request, "User/edit_profile.html", {"msg":"Profile Updated Successfully", "user": user})

    return render(request, "User/edit_profile.html", {"user": user})

def update_password(request):
    user = tbl_user.objects.get(id=request.session.get("uid"))
    if request.method == "POST":
        old_password = request.POST.get("old_password")
        new_password = request.POST.get("new_password")
        confirm_password = request.POST.get("confirm_password")
        if user.user_password != old_password:
            return render(request, "User/update_password.html", {"msg":"Invalid Old Password", "user": user})

        if new_password != confirm_password:
            return render(request, "User/update_password.html", {"msg":"Passwords Do Not Match", "user": user})

        user.user_password = new_password
        user.save()
        return render(request, "User/profile.html", {"msg":"Password Updated Successfully", "user": user})
    else:
        return render(request, "User/update_password.html", {"user": user}) 

# def career_assessment(request):
#     user = tbl_user.objects.get(id=request.session.get("uid"))
#     if "uid" not in request.session:
#         return redirect("Guest:Login")

#     if request.method == "POST":
#         try:
#             tech = int(request.POST.get("tech"))
#             bio = int(request.POST.get("bio"))
#             math = int(request.POST.get("math"))
#             creative = int(request.POST.get("creative"))
#             leadership = int(request.POST.get("leadership"))
#             communication = int(request.POST.get("communication"))
#             problem = int(request.POST.get("problem"))
#             marks = int(request.POST.get("marks"))
#             risk = int(request.POST.get("risk"))

#             input_data = np.array([[
#                 tech, bio, math, creative,
#                 leadership, communication,
#                 problem, marks, risk
#             ]])

#             input_data = scaler.transform(input_data)

#             print(input_data)

#             prediction = model.predict(input_data)
#             predicted_class = int(prediction[0])

#             career_map = {
#                 0: "Software Engineer",
#                 1: "Data Scientist",
#                 2: "Doctor",
#                 3: "Civil Engineer",
#                 4: "Chartered Accountant",
#                 5: "Graphic Designer",
#                 6: "Government Officer"
#             }

#             result = career_map.get(predicted_class, "General Career")

#             confidence = np.max(model.predict_proba(input_data)) * 100

#             assessment = tbl_assessment.objects.create(
#             user_id=user,
#             tech=tech,
#             bio=bio,
#             math=math,
#             creative=creative,
#             leadership=leadership,
#             communication=communication,
#             problem=problem,
#             marks=marks,
#             risk=risk,
#             assessment_result=json.dumps(result_json)
#         )

#             return render(request, "User/AIResult.html", {
#                 "result": result,
#                 "confidence": round(confidence, 2)
#             })

#         except Exception as e:
#             print("Prediction Error:", e)
#             return render(request, "User/CareerAssessment.html", {
#                 "error": "Invalid input. Please enter valid numbers."
#             })

#     return render(request, "User/CareerAssessment.html", {"user": user})


import re, json

def career_assessment(request):
    if "uid" not in request.session:
        return redirect("Guest:Login")

    user = tbl_user.objects.get(id=request.session.get("uid"))

    if request.method == "POST":
        try:
            tech = int(request.POST.get("tech"))
            bio = int(request.POST.get("bio"))
            math = int(request.POST.get("math"))
            creative = int(request.POST.get("creative"))
            leadership = int(request.POST.get("leadership"))
            communication = int(request.POST.get("communication"))
            problem = int(request.POST.get("problem"))
            marks = int(request.POST.get("marks"))
            risk = int(request.POST.get("risk"))

            # 🔹 ML Prediction
            input_data = np.array([[tech, bio, math, creative,
                                    leadership, communication,
                                    problem, marks, risk]])

            input_data = scaler.transform(input_data)

            prediction = model.predict(input_data)
            predicted_class = int(prediction[0])

            career_map = {
                0: "Software Engineer",
                1: "Data Scientist",
                2: "Doctor",
                3: "Civil Engineer",
                4: "Chartered Accountant",
                5: "Graphic Designer",
                6: "Government Officer"
            }

            result = career_map.get(predicted_class, "General Career")

            confidence = np.max(model.predict_proba(input_data)) * 100

            # 🔥 Gemini Recommendation
            prompt = f"""
            You are an expert career advisor.

            Primary career: {result}

            Suggest 5 best career options in JSON format ONLY.

            Format:
            [
            {{
                "career": "Career Name",
                "reason": "Why this suits the student",
                "skills": ["skill1", "skill2", "skill3"],
                "future_scope": "Future demand and growth",
                "salary_min": "Minimum annual salary (in INR)",
                "salary_max": "Maximum annual salary (in INR)"
            }}
            ]

            Rules:
            - Salary must be realistic for India
            - Use yearly salary (₹ format or number)
            - Do not add explanation outside JSON

            Student Scores:
            Tech:{tech}, Bio:{bio}, Math:{math}, Creative:{creative},
            Leadership:{leadership}, Communication:{communication},
            Problem:{problem}, Marks:{marks}, Risk:{risk}
            """

            import google.generativeai as genai

            genai.configure(api_key="AIzaSyDJ6id9BhCHlEgzuxy7i3ZjxQNMtY-WD3k")

            modelai = genai.GenerativeModel("gemini-2.5-flash")

            response = modelai.generate_content(prompt)

            match = re.search(r'\[.*\]', response.text, re.DOTALL)
   
            if match:
                try:
                    result_json = json.loads(match.group())
                except:
                    result_json = []
            else:
                result_json = []

            # 💾 Save EVERYTHING
            resultai=tbl_assessment.objects.create(
                user_id=user,
                tech=tech,
                bio=bio,
                math=math,
                creative=creative,
                leadership=leadership,
                communication=communication,
                problem=problem,
                marks=marks,
                risk=risk,
                assessment_result=result_json   # ✅ store JSON
            )

            return render(request, "User/assessment_result.html", {
                "result": result,
                "confidence": round(confidence, 2),
                "recommendations": result_json,
                "user": user
            })

        except Exception as e:
            print("Prediction Error:", e)
            return render(request, "User/CareerAssessment.html", {
                "error": "Invalid input. Please enter valid numbers."
            })

    return render(request, "User/CareerAssessment.html", {"user": user})

def assessment_result(request):
    uid = request.session.get("uid")
    user = tbl_user.objects.get(id=uid)

    results = tbl_assessment.objects.filter(user_id=user).order_by("-assessment_date")

    return render(request, "User/assessment_result.html", {"results": results,"user": user})

def career_recommendations(request):
    if "uid" not in request.session:
        return redirect("Guest:Login")

    user = tbl_user.objects.get(id=request.session.get("uid"))

    # 🟢 Profile-based recommendations
    profile_recommendations = user.user_recommended_career or []

    # 🔵 Latest assessment-based recommendations
    latest_assessment = tbl_assessment.objects.filter(user_id=user).last()

    assessment_recommendations = []
    if latest_assessment:
        assessment_recommendations = latest_assessment.assessment_result
    return render(request, "User/career_recommendations.html", {
        "user": user,
        "profile_recommendations": profile_recommendations,
        "assessment_recommendations": assessment_recommendations,
        "latest_assessment": latest_assessment,
        'user':user
    })

def MentorList(request):
    user = tbl_user.objects.get(id=request.session.get("uid"))
    list=tbl_mentor.objects.all()
    return render(request,'User/ViewMentors.html',{'list':list,"user": user})

def request_mentorship(request, mentor_id):
    uid = request.session.get("uid")
    user = tbl_user.objects.get(id=uid)
    mentor = tbl_mentor.objects.get(id=mentor_id)
    # # Prevent duplicate (already handled in unique_together)
    # if tbl_mentorship_request.objects.filter(user_id=user, mentor_id=mentor).exists():
    #     return render(request, "User/ViewMentors.html", {"msg": "Request Already Sent","user": user})
    if request.method == "POST":
        request_message = request.POST.get("request_message")
        tbl_mentorship_request.objects.create(
            user_id=user,
            mentor_id=mentor,
            request_message=request_message
        )
        return render(request, "User/ViewMentors.html", {"msg": "Request Sent Successfully","user": user})
    else:
        return render(request, "User/RequestMentorship.html", {"user": user,"mentor": mentor})

def myrequests(request):
    uid = request.session.get("uid")
    user = tbl_user.objects.get(id=uid)
    list=tbl_mentorship_request.objects.filter(user_id=user)
    return render(request,'User/MyRequests.html',{'list':list,"user": user})

def Logout(request):
    del request.session["uid"]
    return redirect('Guest:Login')

def career_list(request):
    careers = tbl_career.objects.all()
    return render(request, "User/career_list.html", {"careers": careers})

def career_roadmap(request, id):
    career = tbl_career.objects.get(id=id)
    return render(request, "User/career_roadmap.html", {"career": career})
# Create your views here.
# RandomForestModel = joblib.load("ml_model/career_model.pkl")

# def CareerAssessment(request):

#     if request.method == "POST":

#         tech = int(request.POST.get("tech"))
#         math = int(request.POST.get("math"))
#         creative = int(request.POST.get("creative"))
#         leadership = int(request.POST.get("leadership"))
#         marks = int(request.POST.get("marks"))

#         input_data = np.array([[tech, math, creative, leadership, marks]])

#         prediction = model.predict(input_data)

#         career_map = {
#             0: "Software Engineer",
#             1: "Data Scientist",
#             2: "Doctor",
#             3: "Civil Engineer",
#             4: "Graphic Designer"
#         }

#         result = career_map[int(prediction[0])]

#         return render(request, "User/AIResult.html", {"result": result})

#     return render(request, "User/CareerAssessment.html")