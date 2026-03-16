from django.shortcuts import render,redirect
from . import forms

# Create your views here.
def categoy_form(request):
    if request.method=='POST':
        form=forms.CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form=forms.CategoryForm()
    return render(request,'form.html',{'form':form})        