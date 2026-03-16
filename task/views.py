from django.shortcuts import render,redirect
from task.forms import TaskForm
from task.models import TaskModel

# Create your views here.
def task_form(request):
    if request.method=='POST':
        form=TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form=TaskForm()
    return render(request,'form.html',{'form':form})        


def Edit(request,id):
    data=TaskModel.objects.get(pk=id)
    form=TaskForm(instance=data)

    if request.method=='POST':
        form=TaskForm(request.POST, instance=data)
        if form.is_valid():
            form.save()
            return redirect('home')
        
    return render(request,'form.html',{'form':form}) 


def Delete(request,id):
    data=TaskModel.objects.get(pk=id)
    data.delete()
    return redirect('home')    
