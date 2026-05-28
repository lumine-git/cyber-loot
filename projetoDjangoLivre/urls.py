from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.auth import views as auth_views
from appDjango.views import CyberLoginView
urlpatterns = [
    path('admin/', admin.site.urls),
    path('',include('appDjango.urls')),
    path('',include('api.urls')),
    path('api/',include('api.urls')),

    path("login/",CyberLoginView.as_view(),name="login"),
    path("logout/",auth_views.LogoutView.as_view(),name="logout"),
    
    path("alterar-senha/", auth_views.PasswordChangeView.as_view(template_name="alterar-senha.html",success_url="confirma"),name = "alterarsenha"),
    path("alterar-senha/confirma/", auth_views.PasswordChangeDoneView.as_view(template_name="confirma-senha.html"), name="confirmasenha"),


] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
