from django.db import models

# Create your models here.
class tbl_admin(models.Model):
    admin_name = models.CharField(max_length=100)
    admin_email = models.EmailField(unique=True)
    admin_password = models.CharField(max_length=200)

class tbl_district(models.Model):
    district_name = models.CharField(max_length=100)


class tbl_place(models.Model):
    place_name = models.CharField(max_length=100)
    district = models.ForeignKey(tbl_district, on_delete=models.CASCADE)

    
class tbl_mentor(models.Model):
    mentor_name = models.CharField(max_length=100)
    mentor_email = models.EmailField(unique=True)
    mentor_password = models.CharField(max_length=200)
    mentor_experience = models.IntegerField()
    mentor_specialization = models.CharField(max_length=200)
    mentor_status = models.CharField(max_length=50, default="Pending")
    mentor_status = models.CharField(max_length=50, default="0")