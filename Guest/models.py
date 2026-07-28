from django.db import models
from Admin.models import *

# Create your models here.
class tbl_user(models.Model):
    user_name = models.CharField(max_length=100)
    user_email = models.EmailField(unique=True)
    user_photo = models.ImageField(upload_to='Assets/Photo/',null=True,blank=True)
    user_password = models.CharField(max_length=200)
    user_academic = models.CharField(max_length=100)
    user_created_at = models.DateTimeField(auto_now_add=True)
    user_recommended_career = models.JSONField(null=True,blank=True)
    user_status = models.CharField(max_length=50, default="0")
    place = models.ForeignKey(tbl_place, on_delete=models.CASCADE,null=True,blank=True)


class tbl_career(models.Model):
    career_title = models.CharField(max_length=200)
    career_domain = models.CharField(max_length=200)
    career_description = models.TextField()
    career_salary_min = models.IntegerField(null=True, blank=True)
    career_salary_max = models.IntegerField(null=True, blank=True)