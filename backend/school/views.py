from rest_framework.viewsets import ModelViewSet 
from .models import Student,Courses,Enrollments,Profile,Sports
from .serializers import StudentSerializer,CoursesSerializer,EnrollmentsSerializer,ProfileSerializer 
from rest_framework.permissions import IsAdminUser,IsAuthenticated
from rest_framework.filters import SearchFilter,OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend
"""Instead of writing new APIs for each case, Django REST Framework lets you do this using URL query parameters."""
class StudentViewSet(ModelViewSet):  
    queryset = Student.objects.all()  
    serializer_class = StudentSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    
    """“This line tells Django:This API should support filtering, searching, and sorting.
    It activates 3 engines:
    Backend	                  Purpose
    DjangoFilterBackend	      Filter by exact fields (section, place)
    SearchFilter	          Search inside text fields
    OrderingFilter            Sort results
    ”"""

    filterset_fields = ['section', 'place']

    """Users can filter students by section and place.ex: /Student/?place=Chennai"""
    
    search_fields = ['name']

    """Allow searching inside the name field
    ex: /Student/?search=Pri
    It will return:
     Priya
     Prithvi
     Princy
     Priyanka
    """

    ordering_fields = ['fees', 'age']

    """Allow sorting students by fees or age.
     So this works:
     /Student/?ordering=fees
     Low fees → high fees
     /Student/?ordering=-fees
     High fees → low fees 
     /Student/?ordering=age
     Youngest → oldest
    """
    def get_permissions(self):
        if self.request.method in ['POST', 'PUT', 'PATCH', 'DELETE']:
            return [IsAdminUser()]
        return [IsAuthenticated()]
         