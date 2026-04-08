from django.shortcuts import render,redirect,get_object_or_404
from django.views import View
from .models import Task

# Create your views here.


class TaskListView(View):
    def get(self,request):
        tasks = Task.objects.all()
        return render(request, 'Todo/index.html',{'tasks' : tasks})
    
    def post(self,request):
        title = request.POST.get('title')
        if title:
            Task.objects.create(title=title)
            return redirect('index')

class DeleteTaskView(View):
    def get(self,request,id):
        tasks=Task.objects.get(id=id)
        tasks.delete()
        return redirect("index")
    

class CompleteTaskView(View):
    def get(self,request,id):
        tasks= Task.objects.get(id=id)
        tasks.completed = not tasks.completed
        tasks.save()
        return redirect('index')
    
class UpdateTask(View):
    def get(self,request,id):
        task = get_object_or_404(Task,id=id)
        return render(request, 'Todo/edit.html',{'task':task})
    
    def post(self,request,id):
        task=get_object_or_404(Task,id=id)
        title = request.POST.get('title')

        if title:
            task.title =title
            task.save()
        
        return redirect('index')