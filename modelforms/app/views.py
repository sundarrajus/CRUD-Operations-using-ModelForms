from django.shortcuts import render

# Create your views here.
from app.forms import *
from django.http import HttpResponse

def insert_topic(request):
    ETFO=Topicform()
    d={'ETFO':ETFO}
    if request.method=='POST':
        TFDO=Topicform(request.POST)
        if TFDO.is_valid():
            TFDO.save()
            return HttpResponse('Topic is inserted by using Model Form')
        else:
            return HttpResponse('already exists')
    return render(request,'insert_topic.html',d)


def display_topic(request):
    topics = Topic.objects.all() 
    d = {'topics': topics}
    return render(request,'display_topic.html',d)



def insert_webpage(request):
    EWFO=Webpageform()
    d={'EWFO':EWFO}
    if request.method=='POST':
        WFDO=Webpageform(request.POST)
        if WFDO.is_valid():
            WFDO.save()
            return HttpResponse('New Webpage is inserted by using Model Form')
        else:
            return HttpResponse('Webpage already exists')
    return render(request,'insert_webpage.html',d)

def display_webpage(request):
    webpage = Webpage.objects.all() 
    d = {'webpage': webpage}
    return render(request,'display_webpage.html',d)

def update_topic(request,pk):
    topic=Topic.objects.get(pk=pk)
    ETFO=Topicform(instance=topic)
    d={'ETFO':ETFO}
    if request.method=='POST':
        TFDO=Topicform(request.POST,instance=topic)
        if TFDO.is_valid():
            TFDO.save()
            return HttpResponse('Topic Updated')
        
    return render(request,'update_topic.html',d)

def update_webpage(request,pk):
    topic=Webpage.objects.get(pk=pk)
    EWFO=Webpageform(instance=topic)
    d={'EWFO':EWFO}
    if request.method=='POST':
        WFDO=Webpageform(request.POST,instance=topic)
        if WFDO.is_valid():
            WFDO.save()
            return HttpResponse('Webpage Updated')
    
    return render(request,'update_webpage.html',d)


def delete_topic(request, pk):
    topic = Topic.objects.get(pk=pk)
    if request.method == 'POST':
        topic.delete()
        return HttpResponse('Deleted')
    return render(request, 'delete_topic.html', {'topic': topic})


def delete_webpage(request, pk):
    webpage = Webpage.objects.get(pk=pk)
    if request.method == 'POST':
        webpage.delete()
        return HttpResponse('Deleted')
    return render(request, 'delete_webpage.html', {'webpage': webpage})