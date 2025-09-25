from django.shortcuts import render, redirect

from project4app.form import todo_form
from project4app.models import To_Do


# Create your views here.
def index(request):
    return render(request,'index.html')

def todo(request):
    data=todo_form()
    if request.method=='POST':
        form2=todo_form(request.POST)
        if form2.is_valid():
            form2.save()

    return render(request,"todo_add.html",{"form":data})

def todo_view(request):
    data=To_Do.objects.all()

    print(data)

    return render(request,"second_todo_views.html",{"view":data})

def delete_data(request,id):
    data =To_Do.objects.get(id=id)
    data.delete()
    return redirect("view_data")

def update_data(request,id):
    data =To_Do.objects.get(id=id)



    form1=todo_form(instance=data)

    if request.method=="POST":
        form2=todo_form(request.POST,instance=data)
        if form2.is_valid():
            form2.save()
        return redirect("view_data")
    return render(request,"update.html",{"update":form1})

