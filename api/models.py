from django.db import models

class Task(models.Model):
    IMPORTANCE_CHOICES = [
        ('high', 'High'),
        ('medium', 'Medium'),
        ('low', 'Low'),
    ]

    name = models.CharField(max_length=128)
    description = models.TextField(null=True, blank=True)
    status = models.BooleanField()
    importance_status = models.CharField(choices=IMPORTANCE_CHOICES, default='medium')
    date = models.DateField()

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name
    
    def __repr__(self):
        return self.name