from django.apps import AppConfig
class SchoolConfig(AppConfig):
    name = 'school'
    
class SchoolConfig(AppConfig):
    name = 'school'
    def ready(self):
        import school.signals 