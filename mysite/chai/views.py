from django.shortcuts import render
from .models import Chai_Variety
from django.shortcuts import get_object_or_404

# Create your views here.

def all_chai(request):
    chais= Chai_Variety.objects.all()
    return render(request, 'chai/all_chai.html',{'chais':chais})

def chai_details(request, chai_id):
    chais= get_object_or_404(Chai_Variety,pk=chai_id)
    return render(request, 'chai/all_chai_details.html',{'chai':chais})