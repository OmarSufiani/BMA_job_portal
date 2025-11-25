from django.contrib import admin

# Register your models here.


 # replace with your model
from .models import *

admin.site.register(AcademicQualification)
admin.site.register(EmploymentDetail)
admin.site.register(Job)
admin.site.register(OtherCourse)
admin.site.register(PersonalInfo)
admin.site.register(ProfessionalBody)
admin.site.register(Referee)
admin.site.register(RegistrationMembership)
admin.site.register(Setting)
admin.site.register(Status)
#admin.site.register(User)