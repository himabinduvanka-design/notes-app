from django.shortcuts import render
from .models import Note
from django.contrib.auth.models import User
from django.contrib.auth import login, logout, authenticate
from .forms import RegisterForm

from django.contrib.auth.decorators import login_required


def home(request):
    if request.method == "POST":
        title = request.POST["title"]
        content = request.POST["content"]

        Note.objects.create(
            user=request.user,
            title=title,
            content=content
        )

    notes = Note.objects.filter(user=request.user)

    return render(request, "notes/home.html", {"notes": notes})
from django.shortcuts import redirect

def delete_note(request, id):
    note = Note.objects.get(id=id)
    note.delete()
    return redirect('home')
from django.shortcuts import render, redirect
from .models import Note

def edit_note(request, id):
    note = Note.objects.get(id=id)

    if request.method == "POST":
        note.title = request.POST["title"]
        note.content = request.POST["content"]
        note.save()
        return redirect("home")

    return render(request, "notes/edit_note.html", {"note": note})
def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("home")
    else:
        form = RegisterForm()

    return render(request, "notes/register.html", {"form": form})


def logout_user(request):
    logout(request)
    return redirect("login")
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login

from django.http import HttpResponse

def login_user(request):
    return HttpResponse("Login page is working!")