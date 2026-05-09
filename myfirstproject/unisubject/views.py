from django.shortcuts import render, redirect,Http404
from django.http import HttpResponse
from .models import Subject
from django.contrib.auth.models import User

def index(request):
    subjects = Subject.objects.filter(user=request.user)
    return render(request,'unisubject/index.html',{
        'subjects':subjects
    })
def add(request):
    if request.method == 'POST':
        name=request.POST.get('name')
        grade=request.POST.get('grade')
        status=request.POST.get('status')
        Subject.objects.create(name=name,grade=grade,status=status)
        return redirect ('index')
    else:
        return render(request, 'unisubject/add_subject.html')
def update(request,id):
    subject = Subject.objects.get(id=id)
    if request.method == 'POST':
        name=request.POST.get('name')
        grade=request.POST.get('grade')
        status=request.POST.get('status')
        subject.name=name
        subject.grade=grade
        subject.status=status
        subject.save()
        return redirect('index')
    else:
        return render(request,'unisubject/update_subject.html',{
            'subject':subject
        })
def delete(request,id):
    su=Subject.objects.get(id=id)
    if(request.method=='POST'):
        su.delete()
        return redirect('index')
def register(request):
    if request.method=='POST':
        username=request.POST.get('username')
        email=request.POST.get('email')
        password=request.POST.get('password')
        user = User.objects.create_user(username,email,password)
        return render(request, 'index.html')
    else:
        return render(request,'register.html')
