from django.shortcuts import render,redirect,get_object_or_404
from django.http import HttpResponse
from django.http import JsonResponse
from panel import models
from website import models as user
from website.models import Appoinment
from website.models import Newsletter
import os
# Create your views here.

def login(req):
    if req.method =="POST":
        email = req.POST.get("username")
        password = req.POST.get("password")

        user = models.Basic_info.objects.filter(email=email, password=password).first()
        if user:
            req.session['user_email'] = email
            req.session['is_login'] = True
            req.session.set_expiry(1800)

            resopnse = redirect("/admin/dashboard")
            resopnse.set_cookie('user_email' , email , max_age=3600 )
            return resopnse
        else:
            return render(req,"admin/login.html" , {"error":"invalid user"} )
        
    return render(req,"admin/login.html")
    
def logout(req):
    req.session.flush()
    return redirect("/admin")

def home(req):
    if not req.session.get('is_login'):
        return redirect("admin")
    return render(req,'admin/index.html')

def basic_info(req):
    if not req.session.get('is_login'):
        return redirect("admin")
    
    data = models.Basic_info.objects.first()
    return render(req,'admin/basic_info.html',{'data':data})

# def save_user(req):
#     if req.method == "POST":
#         data = models.Basic_info(
#             name = req.POST.get("name"),
#             email = req.POST.get("email"),
#             mobile = req.POST.get("mobile"),
#             password = req.POST.get("password"),
#             dob = req.POST.get("dob"),
#             gender = req.POST.get("gender"),
#             address = req.POST.get("address"),
#             facebook = req.POST.get("facebook"),
#             twitter = req.POST.get("twitter"),
#             youtube = req.POST.get("youtube"),
#             linkedin = req.POST.get("linkedin"),
#         )
#         data.save()
#     return redirect("basic_info")

def update_user(req, id):
    if not req.session.get('is_login'):
        return redirect("admin")
    data =models.Basic_info.objects.get(id=id)
    if req.method=="POST":
        data.name = req.POST.get("name")
        data.email = req.POST.get("email")
        data.mobile = req.POST.get("mobile")
        data.password = req.POST.get("password")
        if req.POST.get("dob"):
           data.dob = req.POST.get("dob")
        data.gender = req.POST.get("gender")
        data.address = req.POST.get("address")
        data.facebook = req.POST.get("facebook")
        data.twitter = req.POST.get("twitter")
        data.youtube = req.POST.get("youtube")
        data.linkedin = req.POST.get("linkedin")
        data.save()
        return redirect("basic_info")

def slider(req):
    if not req.session.get('is_login'):
        return redirect("admin")
    return render(req,"admin/slider.html")

def save_slider(req):
    if not req.session.get('is_login'):
        return redirect("admin")
    
    print(req.FILES)
    print(req.POST)
    if req.method == "POST":
        slide=models.Slider(
            slider_title=req.POST.get("slider_title"),
            slider_image=req.FILES.get("slider_image"),
        )
        slide.save()
        return redirect("/admin/slider/")
    
def slider_list(req):
    if not req.session.get('is_login'):
        return redirect("admin")
   
    slide= models.Slider.objects.all()
    return render(req,"admin/slider_list.html",{'slide':slide})

def delete_slider(req, id):
    if not req.session.get('is_login'):
        return redirect("admin")
    
    data = models.Slider.objects.get( id=id) 
    if os.path.isfile(data.slider_image.path):
        os.remove(data.slider_image.path)
    data.delete()
    return redirect("/admin/slider_list/")


def manage_about(req):
    if not req.session.get('is_login'):
        return redirect("admin")
    
    data = models.About.objects.first()
    return render(req,"admin/admin_about.html",{"data":data})

def save_about(req):
    if not req.session.get('is_login'):
        return redirect("admin")

    if req.method == "POST":
        data = models.About(
            heading = req.POST.get("heading"),
            heading_description = req.POST.get("heading_description"),
            quality_1 = req.POST.get("quality_1"),
            quality_2 = req.POST.get("quality_2"),
            sub_quality_1 = req.POST.get("sub_quality_1"),
            sub_quality_2 = req.POST.get("sub_quality_2"),
            sub_quality_3 = req.POST.get("sub_quality_3"),
            qlt_title = req.POST.get("qlt_title"),
            about_image = req.FILES.get("about_image")
        )
        data.save()
        return redirect("/admin/manage_about")
  

def update_about(req,id):
    if not req.session.get('is_login'):
        return redirect("admin")

    data = models.About.objects.get(id=id)
    if req.method == "POST":
        data.heading = req.POST.get("heading")
        data.heading_description = req.POST.get("heading_description")
        data.quality_1 = req.POST.get("quality_1")
        data.quality_2 = req.POST.get("quality_2")
        data.sub_quality_1 = req.POST.get("sub_quality_1")
        data.sub_quality_2 = req.POST.get("sub_quality_2")
        data.sub_quality_3 = req.POST.get("sub_quality_3")
        data.qlt_title = req.POST.get("qlt_title")
        if req.FILES.get("about_image"):
            data.about_image = req.FILES.get("about_image")
        data.save()
        return redirect("/admin/manage_about")

def features(req):
    if not req.session.get('is_login'):
        return redirect("admin")
    
    data = models.Features.objects.all()
    return render(req,"admin/features.html",{"data":data})

def save_features(req):
    if not req.session.get('is_login'):
        return redirect("admin")
    
    if req.method== "POST":
        data=models.Features(
        heading = req.POST.get("heading"),
        discription = req.POST.get("discription"),
        icon = req.POST.get("icon")
    )
        data.save()
    return redirect("/admin/features")

def edit_feature(req,id):
    if not req.session.get('is_login'):
        return redirect("admin")
    
    data=models.Features.objects.get(id=id)
    return render(req,"admin/update_features.html",{"data":data})

def update_feature(req,id):
    if not req.session.get('is_login'):
        return redirect("admin")
    
    if req.method=="POST":
        data=models.Features.objects.get(id=id)
        data.heading = req.POST.get("heading")
        data.discription = req.POST.get("discription")
        data.icon = req.POST.get("icon")

        data.save()
        return redirect("/admin/features")
    
def why_choose(req):
    if not req.session.get('is_login'):
        return redirect("admin")
    
    data=models.Why_choose.objects.first()
    return render(req,"admin/why_choose.html",{"data":data})

# def save_why_choose(req):
#     if req.method =="POST":
#         data= models.Why_choose(
#             title = req.POST.get("title"),
#             discription = req.POST.get("discription"),
#             Satisfied_Clients = req.POST.get("Satisfied_Clients"),
#             Complete_Projects = req.POST.get("Complete_Projects"),
#             experience = req.POST.get("experience"),
#             work_done = req.POST.get("work_done"),
#             image = req.FILES.get("image")
#         )
#         data.save()

#     return redirect("/admin/why_choose")
def update_why_choose(req,id):
    if not req.session.get('is_login'):
        return redirect("admin")
    
    data=models.Why_choose.objects.get(id=id)
    if req.method =="POST":
            data.title = req.POST.get("title")
            data.discription = req.POST.get("discription")
            data.Satisfied_Clients = req.POST.get("Satisfied_Clients")
            data.Complete_Projects = req.POST.get("Complete_Projects")
            data.experience = req.POST.get("experience")
            data.work_done = req.POST.get("work_done")
            if req.FILES.get("image"):
                data.image = req.FILES.get("image")
        
            data.save()
            return redirect("/admin/why_choose")
    
def service(req):
    if not req.session.get('is_login'):
        return redirect("admin")
    data = models.Service.objects.all()
    return render(req,"admin/service.html",{"data":data})


def save_service(req):
         if req.method == "POST":
            data = models.Service(
                service_title = req.POST.get("service_title"),
                service_image = req.FILES.get("service_image"),
                service_description = req.POST.get("service_description")
            )
            data.save()
            return redirect("/admin/service")

def update_service(req,id):
    if not req.session.get('is_login'):
        return redirect("admin")
    
    data = models.Service.objects.get(id=id)
    if req.method =="POST":
        data.service_title = req.POST.get("service_title")
        if req.FILES.get("service_image"):
            data.service_image = req.FILES.get("service_image")
        data.service_description = req.POST.get("service_description")
        
        data.save()
        return redirect("/admin/service")
    return render(req, "admin/update_service.html", {"data": data})

def appoinment(req):
    data = Appoinment.objects.all()
    return render(req,"admin/appointment.html",{"data":data})

def delete_appointment(req, id):
    data = Appoinment.objects.filter(id=id)
    data.delete()
    return redirect('appoinment')

def team(req):
    data = models.Weldork_team.objects.all()
    if req.method =="POST":
        data = models.Weldork_team(
            name = req.POST.get("name"),
            position = req.POST.get("position"),
            facebook = req.POST.get("facebook"),
            linkedin = req.POST.get("linkedin"),
            x = req.POST.get("x"),
            instagram =req.POST.get("instagram"),
            profile = req.FILES.get("profile")
        )
        data.save()
        return redirect("team")
    return render(req,"admin/team.html",{"data":data})

def update_team(req,id):
    data = models.Weldork_team.objects.get(id=id)
    if req.method =="POST":
        data.name = req.POST.get("name")
        data.position = req.POST.get("position")
        data.facebook = req.POST.get("facebook")
        data.linkedin = req.POST.get("linkedin")
        data.x = req.POST.get("x"),
        data.instagram =req.POST.get("instagram")
        if req.FILES.get("profile"):
            data.profile = req.FILES.get("profile")
        data.save()
        return redirect("team")
    return render(req,"admin/team_update.html",{"data":data})



def testimonial(req):
    data = models.Testimonial.objects.all()
    if req.method =="POST":
        data = models.Testimonial(
            name = req.POST.get("name"),
            profession = req.POST.get("profession"),
            review = req.POST.get("review"),
            profile = req.FILES.get("profile")
        )
        data.save()
        return redirect('testimonial')
    return render(req,"admin/testimonial.html",{"data":data})

def update_testimonial(req,id):
    data = models.Testimonial.objects.get(id=id)
    if req.method =="POST":
        data.name = req.POST.get("name")
        data.profession = req.POST.get("profession")
        data.review = req.POST.get("review")
        if req.FILES.get("profile"):
            data.profile = req.FILES.get("profile")
        data.save()
        return redirect('testimonial')
    return render(req,"admin/testimonial_update.html",{"data":data})


def newsletter(req):
    a = Newsletter.objects.all()
    return render(req,"admin/newsletter.html",{"a":a})

def delete_newsletter(req,id):
    data = user.Newsletter.objects.filter(id=id)
    data.delete()
    return redirect('newsletter')

def contact_list(req):
    data = user.Contact.objects.all()
    return render(req,"admin/contact_list.html",{"data":data})

def delete_contact(req, id):
    data = user.Contact.objects.filter(id=id)
    data.delete()
    return redirect('contact_list')