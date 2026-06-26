from django.db import models


class Profile(models.Model):
    FREELANCE_CHOICES = [
        ('available','Available'),
        ('not_available','Not Available'),
        ('busy','Busy'),
    ]
    resume_file = models.FileField(upload_to='resume/',blank=True,null=True)
    name = models.CharField(max_length=100)
    title = models.CharField(max_length=100)
    about = models.TextField()
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    location = models.CharField(max_length=100)
    experience_years = models.CharField(max_length=20)
    freelance = models.CharField(max_length=20,choices=FREELANCE_CHOICES,default='avaialble')
    photo = models.ImageField(upload_to='profile/',blank=True)
    linkedin  = models.URLField(blank=True)
    github = models.URLField(blank=True)
    twitter = models.URLField(blank=True)
    instagram = models.URLField(blank=True)

    def __str__(self):
        return self.name
    
    def get_freelance_display_text(self):
        return dict(self.FREELANCE_CHOICES).get(self.freelance,'')
    
class Skill(models.Model):
    name= models.CharField(max_length=50)
    percentage = models.IntegerField()

    def __str__(self):
        return self.name 
    

class Experience(models.Model):
    title = models.CharField(max_length=100)
    company = models.CharField(max_length=100)
    start_date = models.CharField(max_length=20)
    end_date = models.CharField(max_length=20,blank=True,default='present')
    description = models.TextField()

    def __str__(self):
        return f"{self.title} at {self.company}"
    
class Service(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    icon = models.CharField(
        max_length=50,
        default='fas fa-code'
    )
    order = models.IntegerField(default=0)

    class Meta : 
        ordering = ['order']

    def __str__(self):
        return self.title 

class Project (models.Model):
    title= models.CharField(max_length=100)
    description = models.TextField()
    image = models.ImageField(upload_to='projects/',blank=True)
    link = models.URLField(blank=True)
    order = models.IntegerField(default=0)

    class Meta : 
        ordering = ['order']

    def __str__(self):
        return self.title
    
class ContactMessage (models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.TextField()
    created_at=models.DateTimeField(auto_now_add=True)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.name} - {self.subject}"