from django.db import models
from .managers import StudentManager 
class Student(models.Model):
    class_choices=[
        ('I', 'I'),
        ('II', 'II'),
        ('III', 'III'),
        ('IV', 'IV'),
        ('V', 'V'),
        ('VI', 'VI'),
        ('VII', 'VII'),
        ('VIII', 'VIII'),
        ('IX', 'IX'),
        ('X', 'X'),
        ('XI', 'XI'),
        ('XII', 'XII'),
    ]
    name=models.CharField(max_length=20)
    age=models.IntegerField()
    section=models.CharField(max_length=4,choices=class_choices,default='X')
    fees=models.IntegerField()
    place=models.TextField(max_length=20,default='Unknown')
    joinedon=models.DateField(auto_now_add=True) 
    objects=StudentManager()  # Our custom manager, Whenever someone writes Student.objects, use my custom business engine.So Django replaces:
    #DefaultManager → StudentManager. Now Django understands:Student.objects.seniors(),Student.objects.juniors()
    
    photo=models.ImageField(upload_to='student_photos/',null=True,blank=True)
    documents=models.FileField(upload_to='student_documents/',null=True,blank=True)

    def __str__(self):
        return self.name    

class Courses(models.Model):
    course_choices=[
        ('Python','Python'),
        ('Django', 'Django'),
        ('Django Rest Framework', 'Django Rest Framework'),
        ('Data Science', 'Data Science'),
        ('Machine Learning', 'Machine Learning'),
        ('Artificial Intelligence', 'Artificial Intelligence'),
        ('Web Development', 'Web Development'),
        ('App Development', 'App Development'),
        ('Deep Learning', 'Deep Learning'),
        ('Devops', 'Devops'),
        ('Cloud Computing', 'Cloud Computing'),
        ('Cyber Security', 'Cyber Security'),
        ("UI/UX Design", "UI/UX Design"),
        ('Blockchain', 'Blockchain'),
]    
    course_name=models.CharField(max_length=25,choices=course_choices)
    course_duration=models.IntegerField()
    course_fees=models.IntegerField()    
    def __str__(self):
        return self.course_name

class Enrollments(models.Model):
    name=models.ForeignKey(Student,on_delete=models.CASCADE)
    course=models.ForeignKey(Courses,on_delete=models.CASCADE)
    when_enrolled=models.DateField(auto_now_add=True)
    """Composite constraint"""
    class Meta: 
        unique_together=('name','course')

"""One-to-One Relationship Example"""
class Profile(models.Model):
    student=models.OneToOneField(Student,on_delete=models.CASCADE)
    phone=models.IntegerField(null=True,blank=True)
    address=models.TextField(max_length=50,null=True,blank=True)
    
"""Many-to-Many Relationship Example"""    
class Sports(models.Model):
    sport_choices=[
        ('Football','Football'),
        ('Cricket', 'Cricket'), 
        ('Chess', 'Chess'),
        ('Basketball', 'Basketball'),
        ('Tennis', 'Tennis'),
        ('Badminton', 'Badminton'),
        ('Hockey', 'Hockey'),
        ('Volleyball', 'Volleyball'),
        ('Table Tennis', 'Table Tennis'),
        ('Athletics', 'Athletics'),
        ('Swimming', 'Swimming'),
        ('Gymnastics', 'Gymnastics'),
        ('Wrestling', 'Wrestling'),
        ('Boxing', 'Boxing'),
        ('Martial Arts', 'Martial Arts'),
]
    name=models.CharField(max_length=20)
    members=models.ManyToManyField(Student)
    def __str__(self):
        return self.name 