from rest_framework import serializers
from .models import AdEvent, Visitor, Attendees
from datetime import datetime,timedelta
import random
from django.conf import settings


class AdEventSerializer(serializers.ModelSerializer):
    class Meta:
        model = AdEvent
        # fields = "__all__"
        exclude = ("event_name",)


class VisitorSerializer(serializers.ModelSerializer):
    raw_data = serializers.JSONField(read_only=True)
    class Meta:
        model = Visitor
        fields = "__all__"

class AttendeesSerializer(serializers.ModelSerializer):
    raw_data = serializers.JSONField(read_only=True)

    class Meta:
        model = Attendees
        fields = "__all__"