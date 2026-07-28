from django.db import models
from Guest.models import *
from Admin.models import *
from Mentor.models import *
# Create your models here.

class tbl_assessment(models.Model):
    user_id = models.ForeignKey(tbl_user, on_delete=models.CASCADE)
    tech = models.IntegerField()
    bio = models.IntegerField()
    math = models.IntegerField()
    creative = models.IntegerField()
    leadership = models.IntegerField()
    communication = models.IntegerField()
    problem = models.IntegerField()
    marks = models.IntegerField()
    risk = models.IntegerField()
    assessment_result = models.JSONField()
    assessment_date = models.DateTimeField(auto_now_add=True)
    user_status = models.CharField(max_length=50, default="0")

class tbl_mentorship_request(models.Model):
    user_id = models.ForeignKey(tbl_user, on_delete=models.CASCADE)
    mentor_id = models.ForeignKey(tbl_mentor, on_delete=models.CASCADE)
    request_message = models.TextField()
    request_reply = models.TextField(default="")
    request_status = models.CharField(max_length=50, default="Pending")
    request_date = models.DateTimeField(auto_now_add=True)
