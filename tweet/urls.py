from django.contrib import admin
from django.urls import path,include
from django.conf import settings
from django.conf.urls.static import static
from .import views
from .views import HelloApiView, VisitorsView
from .views import MetaWebhookView
from .views import EventView
from .views import AttendeesView




urlpatterns = [
  #  path('',views.index,name='index'),
    path('hello/',HelloApiView.as_view(),name='HelloApiView'),
    path('webhook/',MetaWebhookView.as_view(),name='MetaWebhookView'),
    path('event/',EventView.as_view(),name='EventView'),
    path('visitors/<int:id>/', VisitorsView.as_view(), name='VisitorsView'),
    path('visitors/', VisitorsView.as_view(), name='VisitorsView'),
    path('add_attendees/',AttendeesView.as_view(), name='AttendeesView'),
    path('visitors/', VisitorsView.as_view(), name='VisitorsView'),

]