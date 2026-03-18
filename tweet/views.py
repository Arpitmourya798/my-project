import json

from logging import exception
from turtledemo.penrose import start

from django.apps import AppConfig
from django.core.serializers import serialize
from django.http import JsonResponse
from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.status import HTTP_500_INTERNAL_SERVER_ERROR
from rest_framework.views import APIView
from rest_framework.response import Response
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from rest_framework import status
from rest_framework import viewsets

from .serializers import AdEventSerializer, AttendeesSerializer
from .models import AdEvent, Visitor
from datetime import datetime
from .serializers import VisitorSerializer
from .models import Attendees
#from .models import UserModel
#from .serializers import UserSerializer

#class UserViewSet(viewsets.ModelViewSet):
 #   queryset = UserModel.objects.all()
  #  serializer_class = UserSerializer

#def index(request):
 #   return render(request, 'index.html')


class HelloApiView(APIView):

    def get(self,request):

        data = {

            'message': 'Hello Nivesh how are you ?'

        }

        return JsonResponse(data)

@method_decorator(csrf_exempt, name='dispatch')
class MetaWebhookView(APIView):
    def post(self,request,*args,**kwargs):
        data = json.loads(request.body)
        print("Meta Webhook Data:",data)

        return JsonResponse({"status":"received"})

    def get(self,request,*args,**kwargs):
        return JsonResponse({"status":"ok done"})

@method_decorator(csrf_exempt, name='dispatch')
class EventView(APIView):
    serializer_class = AdEventSerializer

    def get(self,request,*args,**kwargs):

        events = AdEvent.objects
        event_name = request.query_params.get('event_name')
        platform = request.query_params.get('platform')
        currency = request.query_params.get('currency')

        ## filter apply
        min_value = request.query_params.get('min_value')
        max_value = request.query_params.get('max_value')
        exact_value = request.query_params.get('exact_value')
        date = request.query_params.get('date')
        start_date = request.query_params.get('start_date')
        end_date = request.query_params.get('end_date')

        if event_name:
            events = events.filter(event_name=event_name)
        if platform:
            events = events.filter(platform=platform)
        if currency:
            events = events.filter(currency=currency)

        if min_value:
            events = events.filter(value__gte=min_value)
        if max_value:
            events = events.filter(value__lte=max_value)
        if exact_value:
            events = events.filter(value__exact=exact_value)

        if date:
            events = events.filter(created_at__date=date)

        if start_date and end_date:
            events = events.filter(
                created_at__date__range=[start_date,end_date]
            )




        events = events.order_by('-id')

        data = []
        for event in events:
            data.append({
                'platform': event.platform,
                'event_name': event.event_name,
                'id':   event.id,
                'value': event.value,
                'currency': event.currency,
                'created_at': event.created_at,
                #'ended_at': event.ended_at,
            })

        return Response(data,status=status.HTTP_200_OK)










    def post(self, request, *args,**kwargs):
        serializer = self.serializer_class(data=request.data)

        if serializer.is_valid():
            serializer.save(raw_data=request.data)

            # ad_event = AdEvent.objects.create(
            #
            #     platform = data.get("platform","Meta"),
            #     event_name = data.get("event_name"),
            #     value = data.get("value"),
            #     currency = data.get("currency","INR"),
            #     raw_data = data.get("raw_data")
            # )

            return Response(
                {
                    "message": "Webhook working successfully",
                    "data": serializer.data
                },
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


class VisitorsView(APIView):
    serializer_class = VisitorSerializer


    def get(self,request,*args,**kwargs):
      #  name = request.query_params.get('name')
      #  email = request.query_params.get('email')
      #  phone = request.query_params.get('phone')
        id = request.query_params.get('id')

        if id :
            visitors = Visitor.objects.filter(id=id)

            if not visitors.exists():
                return Response(
                    {"error": "Visitor not found"},
                    status=status.HTTP_404_NOT_FOUND
                )

            serializer = VisitorSerializer(visitors, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)

        visitors = Visitor.objects.all().order_by('-id')
        serializer = VisitorSerializer(visitors, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self,request,*args,**kwargs):
        serializer = self.serializer_class(data=request.data)

        if serializer.is_valid():
            serializer.save()

            return Response(
                {
                    "message": "Visiter Added successfully",
                    "data": serializer.data
                },
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    def patch (self,request,id):
        visitor = Visitor.objects.get(id=id)
        serializer = VisitorSerializer(visitor, data=request.data , partial=True)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def delete(self,request,id):
        try:

            visitor = Visitor.objects.get(id=id)
            visitor.delete()


            return Response(
                {"message": "Visitor Deleted successfully"},
                status=status.HTTP_200_OK
            )
        except Visitor.DoesNotExist:

            return Response(
                {"error": "Visitor not found"},
                status=status.HTTP_404_NOT_FOUND
             )





class AttendeesView(APIView):
    serializer_class = AttendeesSerializer
    def get(self,request,*args,**kwargs):
        queryset = Attendees.objects.select_related("visitor","event").all()

        visitor_id = request.GET.get("visitor")
        event_id = request.GET.get("event")

        if visitor_id:
            queryset = queryset.filter(visitor_id=visitor_id)

        if event_id:
            queryset = queryset.filter(event_id=event_id)
        result = []
        for query in queryset:
            result.append({
                "visitor_name": query.visitor.name,
                "event_platform": query.event.platform
            })

        return Response(result, status=status.HTTP_200_OK)
        # id = request.query_params.get('id')
        #
        # if id:
        #     visitors = Visitor.objects.all()
        # else:
        #     visitors = Visitor.objects.all()
        #
        # serializer = AttendeesSerializer(visitors, many=True)
        # return Response(serializer.data, status=status.HTTP_200_OK)

        # platform = request.query_params.get('platform')
    def post(self,request,*args,**kwargs):
        # queryset = Attendees.objects.all()
        # result = {}
        # for query in queryset:
        #     result[query.visitor.name] = query.event.platform

        serializer = self.serializer_class(data=request.data)
        if serializer.is_valid():
            Attendees = serializer.save()

            result = {
                "visitor_name": Attendees.visitor.name,
                "event_platform": Attendees.event.platform,
            }
            return Response(
                {
                    "message": "Attendees Added successfully",
                    "data": result
                },
                status = status.HTTP_201_CREATED

            )
        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST

        )

















