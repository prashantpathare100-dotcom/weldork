from django.urls import path
from . import views

urlpatterns = [
    path('',views.home, name='home'),
    path('about/',views.about, name='about'),
    path('services/',views.services, name='services'),
    path('features/',views.features, name='features'),
    path('team/',views.team, name='team'),
    path('testimonials/',views.testimonials, name='testimonials'),
    path('appoinment/',views.appoinment, name='appoinment'),
    path('contact/',views.contact, name='contact'),
    path('fourzerofour/',views.fourzerofour,name="fourzerofour"),
    path('save_apointmrnt/',views.save_apointmrnt, name="save_apointmrnt"),
    path('save_email/',views.save_email, name="save_email"),
    path('save_contact/', views.save_contact, name="save_contact"),

    
]
