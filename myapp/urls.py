from django.urls import path
#from .views import hello_world - from myapp.views import hello_world
    # or from views import * - to call all the functions
    #from . import views - importing the whole of views
from . import views
#from myapp.views import hello_world

urlpatterns = [
    path('', views.hello_world, name="hello"),
    path('students-list/', views.student_list, name='students-list')
 #   path('', hello_world, name='hello')
]