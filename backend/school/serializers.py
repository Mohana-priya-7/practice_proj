from rest_framework import serializers  
from .models import Student,Courses,Enrollments,Profile
class StudentSerializer(serializers.ModelSerializer): 

    def validate_fees(self, value):
        if value < 10000:
            raise serializers.ValidationError("Fees must be at least 10000.")
        if value > 100000:
            raise serializers.ValidationError("Fees must be less than 100000.")
        return value     

    def validate_name(self, value):
        if len(value) < 3:
            raise serializers.ValidationError("Name must be at least 3 characters long.")

    class Meta:  
        model = Student  
        fields = '__all__'

    #This meta cclass connects serializer to Student table.Meaning:Convert all fields of Student model to JSON and back.
    # So StudentSerializer handles:name, age, section, fees, place, joinedon   

class CoursesSerializer(serializers.ModelSerializer):  
    class Meta:  
        model = Courses  
        fields = '__all__'
class EnrollmentsSerializer(serializers.ModelSerializer):
    student=StudentSerializer(read_only=True)
    course=CoursesSerializer(read_only=True)

    #Enrollments table stores:student_id,course_id.But API should show:
    """ {
            "student": { "name": "Priya", "section": "X" },
            "course": { "course_name": "Django" }
        }
        So this line tells Django:When showing enrollment, expand student and course into full JSON.
    """

    class Meta:  
        model = Enrollments  
        fields = '__all__' 
class ProfileSerializer(serializers.ModelSerializer):  
    student=StudentSerializer(read_only=True)
    class Meta:  
        model = Profile  
        fields = '__all__'

"""This means:Show student details inside profile response.
Profile JSON becomes:
{
  "student": { "name": "Priya", "age": 18 },
  "phone": 9876543210,
  "address": "Chennai"
}"""        