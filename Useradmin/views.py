from django.contrib import messages
from django.contrib.auth import (
    login as auth_login, authenticate, login,
)
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.views import LoginView
from django.http import HttpResponseRedirect
from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.views import generic
from django.views.generic import UpdateView
from django.views.generic.base import TemplateView, View

from Chat.forms import ThreadForm
from Chat.models import ThreadModel
from Chat.views import CreateThread
from .filters import MyUserFilter
from .forms import MySignUpForm, MyUserEditForm, CommentForm
from .models import MyUser, Comment
from django.utils.translation import gettext as _

# @authors: Sandra, Laura, Maren


#Sandra
def signup(request):
    if request.method == 'POST':
        form = MySignUpForm(request.POST, request.FILES)
        password1 = request.POST == 'password1'
        pw = str(password1)
        print('pw: ', pw)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = MySignUpForm()
    return render(request, 'signup.html', {
        'form': form,
        'validation_error': get_pw_validation_error()
    })

# Maren
def get_pw_validation_error():
    return _(
        "Dein Passwort muss mindestens acht Buchstaben haben und darf nicht nur aus Zahlen bestehen. Es darf deinem "
        "Benutzernamen nicht zu sehr ähneln und darf nicht zu verbreitet sein. "
    )

 # Sandra
def login_request(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                myuser = MyUser.objects.get(username=username)
                if myuser.id == 1 and not myuser.is_superuser:
                    myuser.set_superuser()
                messages.info(request, f"You are now logged in as {username}.")
                return redirect("home")
            else:
                messages.error(request, "Invalid username or password.")
        else:
            messages.error(request, "Invalid username or password.")
    form = AuthenticationForm()
    return render(request, 'registration/login.html', {"login_form": form,
                                                       "validation_error": login_error()})


def login_error():
    return (
        "Dein Username oder Passwort ist falsch."
    )

 # Laura
def my_user_list_view(request):
    users = MyUser.objects.all()
    template_name = 'myuser_list.html'
    myFilter = MyUserFilter(request.GET, queryset=users)
    users = myFilter.qs

    context = {'users': users, 'filter': myFilter}
    return render(request, template_name, context)

 # Sandra, Maren
def myuser_detail(request, **kwargs):
    myuser_id = kwargs['pk']
    myuser = MyUser.objects.get(id=myuser_id)
    author = request.user

    # Add comment
    if request.method == 'POST':
        form = CommentForm(request.POST)
        form.instance.author = author
        form.instance.userprofile = myuser
        # überprüfe, ob User nicht sein eigenes Profil kommentiert
        if form.is_valid() and form.instance.author != form.instance.userprofile:
            form.save()
        else:
            print(form.errors)

    comments = Comment.objects.filter(userprofile=myuser)

    # Finde Thread des Users mit dem User aus diesem Profil, wenn er existiert, sonst erstelle neuen
    # (Dies ist der zweite mögliche Zugang zu den Nachrichten/Chats - diesmal über die User-Detail-Ansicht)
    if ThreadModel.objects.filter(user=request.user, receiver=myuser).exists():
        thread = ThreadModel.objects.filter(user=request.user, receiver=myuser)[0]
    else:
        thread = ThreadModel.objects.create(user=request.user, receiver=myuser)
        #thread.save()

    context = {'that_one_user': myuser,
               'comments': comments,
               'comment_form': CommentForm,
               'author': author,
               'thread': thread}
    return render(request, 'myuser_detail.html', context)

# Sandra
def myuser_edit(request, pk):
    myuser = MyUser.objects.get(id=pk)
    if myuser == request.user:
        form = MyUserEditForm(instance=myuser)
    else:
        return redirect('myuser-detail', pk)

    if request.method == 'POST':
        form = MyUserEditForm(request.POST, request.FILES, instance=myuser)
        if form.is_valid():
            print('ist es valid')
            form.save()
            return redirect('myuser-detail', pk)

    context = {'form': form}
    return render(request, 'myuser_edit.html', context)

# Laura
@login_required(login_url='/useradmin/login')
def vote(request, pk: str, up_or_down: str):
    comment = Comment.objects.get(id=int(pk))

    author = request.user
    userprofile_id = comment.userprofile.id
    author_comment = comment.author

    print('Author: ', author)
    print('Userprofile: ', comment.userprofile)
    print('okokok: ', author_comment)
    if author != comment.userprofile and author != author_comment:
        comment.vote(author, up_or_down)

    return redirect('myuser-detail', pk=userprofile_id)

# Laura
def agb(request):
    return render(request, 'agb.html', {})
