"""
URL configuration for impactlife project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from unity import views

## for images upload as well
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # FIX: This line maps the root URL (/) to your homepage view.
    path('', views.homepage, name='home'),

    # Existing paths
    path('index', views.homepage),
    path('home', views.homepage), # alternate home path

    path('about', views.aboutpage, name='about'),
    path('support/', views.supportpage, name='support'),
    path('education/', views.educationpage, name='education'),
    path('empower/', views.empowerpage, name='empower'),
    path('about.html', views.aboutpage),

    path('contact', views.contactpage, name='contact'),

    path('volunteer/', views.volunteerpage, name='volunteer'),
    path('subscribe', views.subscribe, name='subscribe'),
    path('donation/', views.donationpage, name='donation'),
    path('donate/', views.donate, name='donate'),
    path('analytics/', views.analytics_page, name='analytics'),
    path('thank-you/', views.thank_you_page, name='thank_you'),
    path('admin_signup192610', views.admin_signup192610page, name='admin_signup192610'),
    path('login192610/', views.login192610page, name='login192610'),
    path('admin_dashboard199610', views.admin_dashboard199610page, name='admin_dashboard'),
    path('admin_donations/', views.admin_donations_page, name='admin_donations'),
    path('admin_donations/edit/<int:donation_id>/', views.admin_edit_donation, name='admin_edit_donation'),
    path('admin_donations/delete/<int:donation_id>/', views.admin_delete_donation, name='admin_delete_donation'),
    path('admin_users/', views.admin_users_page, name='admin_users'),
    path('admin_create_user/', views.admin_create_user_page, name='admin_create_user'),
    path('admin_subscribers/', views.admin_subscribers_page, name='admin_subscribers'),
    path('admin_volunteers/', views.admin_volunteers_page, name='admin_volunteers'),
    path('admin_analytics/', views.admin_analytics_page, name='admin_analytics'),
    path('admin_settings/', views.admin_settings_page, name='admin_settings'),
    path('logout192610/', views.logout192610page, name='logout192610'),
    

    path('admin/', admin.site.urls),
]

# Serve static files and media files during development
if settings.DEBUG:
    # Prefer serving from STATICFILES_DIRS during development (files under BASE_DIR/static)
    if getattr(settings, 'STATICFILES_DIRS', None):
        urlpatterns += static(settings.STATIC_URL, document_root=settings.STATICFILES_DIRS[0])
    else:
        urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
