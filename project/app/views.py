from django.shortcuts import render , HttpResponse
from django.core.mail import send_mail
from django.http import HttpResponse


# Create your views here.

def landing(req):
    return render(req, 'landing.html')

def sendemail(req):
    send_mail("Django Mail","From test mail","gour98699@gmail.com",["gour98699@gmail.com"],fail_silently=False)
    return HttpResponse("mail successfully send.")
