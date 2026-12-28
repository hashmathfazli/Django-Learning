from django.core.validators import MaxValueValidator, MinValueValidator
from django.conf import settings
from django.db import models

class Student(models.Model):

    name = models.CharField(max_length=100)
    age = models.PositiveSmallIntegerField(validators=[MinValueValidator(1), MaxValueValidator(120)])
    course = models.CharField(max_length=100)
    email = models.EmailField()
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="student_record",
        help_text="Assign this record to the student's login account.",
    )

    def __str__(self):
        return self.name
