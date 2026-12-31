from django.shortcuts import render
from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.

def print_hello(request):
    movie_data = {
        'movies' : 
        [ {
            "title":"GodFather",
            "summery":"story of a father and it son",
            "year":1998,
            "sucess":True
        },
        {
            "title":"Goda",
            "year":2020,
            "sucess":True
        },
        {
            "title":"Father",
            "summery":"About a bad Father",
            "year":2004,
            "sucess":False
        },
        {
            "title":"God of War",
            "summery":"Based on a Game",
            "year":2009,
            "sucess":True
        }
        ]
    }
    return render(request,'hello.html',movie_data)
