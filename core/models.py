from django.db import models

class Client(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    age = models.IntegerField()
    weight = models.FloatField()
    goal = models.CharField(max_length=100)

    def __str__(self):
        return self.name

from django.utils import timezone

class Membership(models.Model):
    client = models.ForeignKey(Client, on_delete=models.CASCADE)
    start_date = models.DateField()
    end_date = models.DateField()

    def is_active(self):
        return self.start_date <= timezone.now().date() <= self.end_date

    def __str__(self):
        return f"{self.client.name} Membership"
class SMSLog(models.Model):
    phone = models.CharField(max_length=15)
    message = models.TextField()
    sent_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"SMS to {self.phone}"
class CalorieLog(models.Model):
    client = models.ForeignKey(Client, on_delete=models.CASCADE)
    food_name = models.CharField(max_length=100)
    calories = models.IntegerField()
    date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.client.name} - {self.food_name}"
class CalorieLog(models.Model):
    client = models.ForeignKey(Client, on_delete=models.CASCADE)
    food_name = models.CharField(max_length=100)
    calories = models.IntegerField()
    date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.client.name} - {self.food_name}"

