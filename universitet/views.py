# from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def universitet(request):
    html = """
        <h1>Universitet</h1>
    """
    return HttpResponse(html)