from django.urls import path

from . import views

app_name = "core"

urlpatterns = [
    path("", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("healthcare-services/", views.healthcare_services, name="healthcare_services"),
    path("activities/", views.activities, name="activities"),
    path("activities/<slug:slug>/", views.activity_detail, name="activity_detail"),
    path("contact/", views.contact, name="contact"),
    path("sitemap/", views.sitemap, name="sitemap"),
    path("kickoff/", views.kickoff, name="kickoff"),
    path("ui-ux/", views.ui_ux, name="ui_ux"),
]
