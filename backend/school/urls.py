from rest_framework.routers import DefaultRouter
from school.views import StudentViewSet  
router=DefaultRouter()
router.register('Student', StudentViewSet)
urlpatterns =router.urls