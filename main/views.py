import random
from django.shortcuts import render

quotes = [
    "Believe you can and you're halfway there.",
    "Push yourself, because no one else will.",
    "Hard work beats talent when talent doesn’t work hard.",
    "Stay positive, work hard, make it happen."
]

def home(request):
    quote = random.choice(quotes)
    return render(request, "home.html", {"quote": quote})

def about(request):
    return render(request, "about.html")

def contact(request):
    return render(request, "contact.html")
