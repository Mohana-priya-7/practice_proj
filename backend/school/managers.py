from django.db import models
    
"""Custom Managers 
   A Custom Manager lets you write reusable business queries inside the model instead of repeating filters everywhere.
   Models describe data , Managers describe business rules
"""
class StudentManager(models.Manager):  
    def seniors(self):
        return self.filter(section__in=['X','XI','XII'])
    def juniors(self): 
        return self.filter(section__in=['I','II','III','IV','V']) 
    def from_place(self,place):
        return self.filter(place__iexact=place)
    def high_fees(self):
        return self.filter(fees__gt=70000) 
    def low_fees(self):
        return self.filter(fees__lt=40000)
    def scholarship_students(self):
        return self.filter(fees__lt=20000)
    def names_starting_with(self,letter):
        return self.filter(name__istartswith=letter)