from django.shortcuts import render

# Create your views here.
@api_view(['GET', 'POST'])
def my_api(request):
   """
   this is a test api
   """
   