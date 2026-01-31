from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User
# Create your models here.

class Chai_Variety(models.Model):
    CHAI_TYPE_CHOICE=[
        ('ML','MASALA'),
        ('GR','GINGER'),
        ('LM','LEMON'),
        ('KL','KIWI'),
        ('PL','PLAIN'),
        ('EL','ELACHI')
    ]
    name=models.CharField(max_length=100)
    image=models.ImageField(upload_to='chais/')
    date_added=models.DateTimeField(default=timezone.now)
    type=models.CharField(max_length=2,choices=CHAI_TYPE_CHOICE)
    discription=models.TextField(default='')


    def __str__(self):
        return self.name

#one to many
class ChaiReview(models.Model):
    chai=models.ForeignKey(Chai_Variety, on_delete=models.CASCADE, related_name="Reviews")
    user=models.ForeignKey(User, on_delete=models.CASCADE)
    rating=models.IntegerField()
    comments=models.TextField()
    date_added=models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.user.username} review for {self.chai.name}"
    
# Many to Many 
class Store(models.Model):
    name=models.CharField(max_length=100)
    location=models.CharField(max_length=100)
    chai_varities=models.ManyToManyField(Chai_Variety,related_name="stores")

    def __str__(self):
        return self.name
    
#one to one

class ChaiCertificates(models.Model):
    chai=models.OneToOneField(Chai_Variety, on_delete=models.CASCADE)
    certificate_numbers=models.CharField(max_length=100)
    issued_date=models.DateTimeField(default=timezone.now)
    valid_until=models.DateTimeField()

    def __str__(self):
        return f"certificate of {self.name.chai}"
