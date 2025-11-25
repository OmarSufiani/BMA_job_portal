from django.db import models
from django.contrib.auth.models import User
  # If it's in the same app
# or
from django.contrib.auth import get_user_model
User = get_user_model()


class CustomUser(models.Model):
    id = models.IntegerField(primary_key=True, null=False)
    first_name = models.CharField(max_length=100, null=True)
    last_name = models.CharField(max_length=100, null=True)
    email = models.EmailField(max_length=100, null=True)
    password = models.CharField(max_length=255, null=True)
    role = models.CharField(max_length=10, choices=[('admin', 'Admin'), ('user', 'User')], default='user')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class AcademicQualification(models.Model):
    user = models.ForeignKey(User, to_field='id', on_delete=models.CASCADE)
    instituition_name = models.CharField(max_length=100, null=True)
    admno = models.CharField(max_length=100, null=True)
    area_of_study = models.CharField(max_length=100, null=True)
    specialization = models.CharField(max_length=100, null=True)
    award = models.CharField(max_length=100, null=True)
    course = models.CharField(max_length=100, null=True)
    grade = models.CharField(max_length=20, null=True)
    examiner = models.CharField(max_length=50, null=True)
    certificate_no = models.CharField(max_length=50, null=True)
    start_date = models.DateField(null=True)
    end_date = models.DateField(null=True)
    graduation_date = models.DateField(null=True)


class EmploymentDetail(models.Model):
    user = models.ForeignKey(User, to_field='id', on_delete=models.CASCADE)
    designation = models.CharField(max_length=100, null=True)
    gross_salary = models.CharField(max_length=50, null=True)
    department = models.CharField(max_length=50, null=True)
    duties = models.TextField(null=True)
    start_date = models.DateField(null=True)
    end_date = models.DateField(null=True)


class Job(models.Model):
    AdvertNo = models.CharField(max_length=50)
    user = models.ForeignKey(User, to_field='id', on_delete=models.CASCADE, null=True)
    position = models.CharField(max_length=100)
    description = models.TextField(null=True)
    job_scale = models.CharField(max_length=50)
    ministry = models.CharField(max_length=100)
    no_vacancies = models.IntegerField()
    years_exp = models.IntegerField()
    Advert_category = models.CharField(max_length=10, choices=[('open', 'Open'), ('closed', 'Closed')])
    advert_date = models.DateField()
    advert_close_date = models.DateField()


class OtherCourse(models.Model):
    user = models.ForeignKey(User, to_field='id', on_delete=models.CASCADE)
    instituition_name = models.CharField(max_length=100, null=True)
    course_name = models.CharField(max_length=100, null=True)
    certificate_no = models.CharField(max_length=30, null=True)
    start_date = models.DateField(null=True)
    end_date = models.DateField(null=True)


class PersonalInfo(models.Model):
    user = models.ForeignKey(User, to_field='id', on_delete=models.CASCADE)
    salutation = models.CharField(max_length=10, null=True)
    lastname = models.CharField(max_length=50, null=True)
    firstname = models.CharField(max_length=50, null=True)
    secondname = models.CharField(max_length=50, null=True)
    dob = models.DateField(null=True)
    gender = models.CharField(max_length=10, choices=[('Male', 'Male'), ('Female', 'Female'), ('Other', 'Other')], null=True)
    kra_pin = models.CharField(max_length=20, null=True)
    disability_status = models.CharField(max_length=3, choices=[('Yes', 'Yes'), ('No', 'No')], null=True)
    disability_details = models.TextField(null=True)
    regno_disability = models.CharField(max_length=50, null=True)
    home_county = models.CharField(max_length=50, null=True)
    constituency = models.CharField(max_length=50, null=True)
    subcounty = models.CharField(max_length=50, null=True)
    ward = models.CharField(max_length=50, null=True)
    postall_adress = models.CharField(max_length=100, null=True)
    postalcode = models.CharField(max_length=10, null=True)
    town = models.CharField(max_length=50, null=True)
    mobile_number = models.CharField(max_length=20, null=True)
    email = models.EmailField(max_length=100, null=True)
    contact_person = models.CharField(max_length=100, null=True)
    contact_person_no = models.CharField(max_length=20, null=True)
    current_employer = models.CharField(max_length=100, null=True)
    position_held = models.CharField(max_length=100, null=True)
    effective_date = models.DateField(null=True)


class ProfessionalBody(models.Model):
    user = models.ForeignKey(User, to_field='id', on_delete=models.CASCADE)
    instituition_name = models.CharField(max_length=100, null=True)
    admno = models.CharField(max_length=100, null=True)
    area_of_study = models.CharField(max_length=100, null=True)
    specialization = models.CharField(max_length=100, null=True)
    award = models.CharField(max_length=100, null=True)
    course = models.CharField(max_length=100, null=True)
    grade = models.CharField(max_length=20, null=True)
    examiner = models.CharField(max_length=50, null=True)
    certificate_no = models.CharField(max_length=50, null=True)
    start_date = models.DateField(null=True)
    end_date = models.DateField(null=True)
    graduation_date = models.DateField(null=True)


class Referee(models.Model):
    user = models.ForeignKey(User, to_field='id', on_delete=models.CASCADE)
    fullname = models.CharField(max_length=100, null=True)
    email = models.EmailField(max_length=100, null=True)
    occupation = models.CharField(max_length=50, null=True)
    postal_code = models.IntegerField(null=True)
    postal_town = models.CharField(max_length=30, null=True)
    known_period = models.IntegerField(null=True)
    mobile_number = models.CharField(max_length=30, null=True)
    address = models.CharField(max_length=50, null=True)


class RegistrationMembership(models.Model):
    user = models.ForeignKey(User, to_field='id', on_delete=models.CASCADE)
    professional_body = models.CharField(max_length=50, null=True)
    membership_type = models.CharField(max_length=50, null=True)
    regno = models.CharField(max_length=30, null=True)
    date_renewed = models.DateField(null=True)
    next_renewal = models.DateField(null=True)


class Setting(models.Model):
    site_title = models.CharField(max_length=255, null=True)
    admin_email = models.EmailField(max_length=255, null=True)


class Status(models.Model):
    job = models.ForeignKey(Job, on_delete=models.CASCADE, null=True)
    user = models.ForeignKey(User, to_field='id', on_delete=models.CASCADE, null=True)
    job_status = models.CharField(max_length=50, default='PROCESSING OF APPLICATION IN PROGRESS')
    date_applied = models.DateField(auto_now_add=True)
    remarks = models.TextField(null=True)
