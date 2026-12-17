from django.shortcuts import render,redirect
from panel import models
from website.models import Appoinment
from website.models import Newsletter
from .import models as user
from django.http import HttpResponse
# Create your views here.
def home(request):

    data = models.Basic_info.objects.first()
    slider_data= models.Slider.objects.all()
    about_data = models.About.objects.first()
    features_data =models.Features.objects.all()
    why_data = models.Why_choose.objects.first()
    service_data = models.Service.objects.all()
    Weldork_team = models.Weldork_team.objects.all()
    testimonial = models.Testimonial.objects.all()
    obj={"data":data,
         "slider_data":slider_data,
         "about_data":about_data,
         "features_data":features_data,
         "why_data":why_data,
         "service_data":service_data,
         "Weldork_team":Weldork_team,
         "testimonial":testimonial
    }
    return render(request, 'user/index.html',obj)

def about(request):
    features = models.Features.objects.all()
    Weldork_team = models.Weldork_team.objects.all()
    about_data = models.About.objects.first()
    data = models.Basic_info.objects.first()
    obj={"data":data,
        "about_data":about_data,
        "Weldork_team":Weldork_team,
        "features":features
        }
    return render(request, 'user/about.html',obj)

def services(request):
    data = models.Basic_info.objects.first()
    service_data = models.Service.objects.all()
    Weldork_team = models.Weldork_team.objects.all()
    testimonial = models.Testimonial.objects.all()
    obj={
        "data":data,
        "service_data":service_data,
        "Weldork_team":Weldork_team,
        "testimonial":testimonial

    }
    return render(request, 'user/service.html',obj)

def features(request):
    data = models.Basic_info.objects.first()
    service_data = models.Service.objects.all()
    features_data =models.Features.objects.all()
    why_data = models.Why_choose.objects.first()
    obj={
        "data":data,
        "service_data":service_data,
         "features_data":features_data,
         "why_data":why_data,

    }
    return render(request, 'user/feature.html',obj)

def team(request):
    data = models.Basic_info.objects.first()
    Weldork_team = models.Weldork_team.objects.all()
    obj={
        "data":data,
        "Weldork_team":Weldork_team,

    }
    return render(request, 'user/team.html',obj)

def testimonials(request):
    data = models.Basic_info.objects.first()
    testimonial = models.Testimonial.objects.all()
    obj={
        "data":data,
        "testimonial":testimonial
    }

    return render(request, 'user/testimonial.html',obj)

def appoinment(request):
    data = models.Basic_info.objects.first()
    return render(request, 'user/appoinment.html',{"data":data})

def contact(request):
    data = models.Basic_info.objects.first()
    return render(request, 'user/contact.html',{"data":data})

def fourzerofour(request):
    data = models.Basic_info.objects.first()
    return render(request, 'user/404.html',{"data":data})

def save_apointmrnt(req):
    if req.method =="POST":
        data = Appoinment(
            name = req.POST.get("name"),
            email = req.POST.get("email"),
            mobile = req.POST.get("mobile"),
            choose_service = req.POST.get("choose_service"),
            message = req.POST.get("message")
        )
        data.save()
        return redirect("/")


def save_email(req):
    if req.method =="POST":
        data = Newsletter(
            email = req.POST.get("email")
        )
        data.save()
    return redirect("/")

def save_contact(req):
    if req.method =="POST":
        data = user.Contact(

            name = req.POST.get("name"),
            email = req.POST.get("email"),
            mobile = req.POST.get("mobile"),
            subject = req.POST.get("subject"),
            message = req.POST.get("message")

        )
        data.save()
    return redirect("/contact/")
