from django.shortcuts import render,redirect
from django.contrib.auth import login,authenticate
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required   
from .models import *
# Create your views here.


def register_view(request):
    if request.method=='POST':
     username=request.POST.get('username')
     password=request.POST.get('password')
     user=User.objects.create_user(username=username,password=password)
     return redirect('login')

    return render(request,'register.html')


def login_view(request):
    if request.method=='POST':
     username=request.POST.get('username')
     password=request.POST.get('password')
     if not username and not password:
        return render(request,'login.html',context={'error':'INVALID'})
    
     user=authenticate(request,username=username,password=password)
     login(request,user=user)
     return redirect('request')

    return render(request,'login.html')



def Request_view(request):
   request=Requsts.objects.all()
   return render(request,'Requets.html',context={'request':request})



@login_required
def queue_list(request):
    requests = Requsts.objects.all().order_by('queue_number')
    return render(request, 'queue_list.html', {'requests': requests})



@login_required
def create_request(request):
    if request.method == 'POST':
        Requsts.objects.create(
            client=request.user,
            service=request.POST['service']
        )
        return redirect('my_requests')
    return render(request, 'create_requests.html')




@login_required
def my_requests(request):
    requests = Requsts.objects.filter(client=request.user)
    return render(request, 'my_requests.html', {'requests': requests})



@login_required
def notifications(request):
    notes = Notification.objects.filter(user=request.user)
    return render(request, 'notifications.html', {'notifications': notes})