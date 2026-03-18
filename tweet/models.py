from django.db import models
from django.conf import settings




class AdEvent(models.Model):
     platform = models.CharField(max_length=120)
     event_name = models.CharField(max_length=120)
     value = models.IntegerField(null=True,blank=True)
     currency = models.CharField(max_length=120)
     raw_data = models.TextField(null=True,blank=True)
     created_at = models.DateTimeField(auto_now_add=True)

     def __str__(self):
         return f"{self.platform} - {self.event_name}"


class Visitor(models.Model):
    name = models.CharField(max_length=120)
    email = models.CharField(max_length=120)
    phone = models.CharField(max_length=120)

    def __str__(self):
        return f"{self.name} {self.email}"


class Attendees(models.Model):
    visitor = models.ForeignKey('Visitor', on_delete=models.SET_NULL, null=True, blank=True, related_name='visitor')
    event = models.ForeignKey('AdEvent', on_delete=models.SET_NULL, null=True, blank=True, related_name='event')

    def __str__(self):
        return f"{self.visitor} - {self.event}"