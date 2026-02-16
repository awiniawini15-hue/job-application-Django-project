from django.db import models


# Create your models here.


class Jobapplication(models.Model):
    # Fixed choices for the application's current status
    STATUS_CHOICES = [
        ('pending', 'Pending Review'),
        ('interview', 'Interview Scheduled'),
        ('rejected', 'Rejected'),
        ('hired', 'Hired'),
    ]

  
    full_name = models.CharField(max_length=100)
    

    email = models.EmailField()

    phone_number = models.CharField(max_length=15, blank=True)
    

    position_applied = models.CharField(max_length=100)
    

    desired_salary = models.DecimalField(max_digits=10,decimal_places=0, null=True, blank=True)
    

    application_status = models.CharField(max_length=15, choices=STATUS_CHOICES,  default='pending')
    
    
    is_available_full_time = models.BooleanField(default=True)


    recruiter_notes = models.TextField(blank=True)

    def __str__(self):
        return f"{self.full_name}"