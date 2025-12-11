from django.db import models
from django.contrib.auth.models import User

# ------------------------------
# STUDENT MODEL
# ------------------------------
class Student(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    mobile = models.CharField(max_length=20, null=True, blank=True)
    password = models.CharField(max_length=50)

    def __str__(self):
        return self.name


# ------------------------------
# ECO SUGGESTION MODEL
# ------------------------------
class EcoSuggestion(models.Model):

    CATEGORY_CHOICES = (
        ("Energy Saving", "Energy Saving"),
        ("Waste Management", "Waste Management"),
        ("Recycling", "Recycling"),
        ("Water Conservation", "Water Conservation"),
        ("Pollution Control", "Pollution Control"),
        ("Other", "Other")
    )

    STATUS_CHOICES = (
        ("Pending", "Pending"),
        ("Approved", "Approved"),
        ("Implemented", "Implemented"),
        ("Rejected", "Rejected"),
    )

    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    description = models.TextField()
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="Pending")
    votes = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


# ------------------------------
# VOTE MODEL
# ------------------------------
class Vote(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    suggestion = models.ForeignKey(EcoSuggestion, on_delete=models.CASCADE)

    class Meta:
        unique_together = ('student', 'suggestion')  # Prevent double voting

    def __str__(self):
        return f"{self.student.name} voted {self.suggestion.title}"


class Announ_tbl(models.Model):
    dates=models.CharField(max_length=50)
    title=models.CharField(max_length=50)
    des=models.CharField(max_length=200,null=True,blank=True)


class Announcement(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    date = models.CharField(max_length=20)

    def __str__(self):
        return self.title

