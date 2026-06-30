from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages



def login_view(request):

    if request.method == "POST":

        email = request.POST.get("email")
        password = request.POST.get("password")


        user = authenticate(
            request,
            username=email,
            password=password
        )


        if user:

            login(request,user)

            return redirect("home")


        else:
            messages.error(
                request,
                "Invalid email or password"
            )


    return render(
        request,
        "accounts/login.html"
    )


def register(request):

    if request.method=="POST":

        name = request.POST.get("name")
        email = request.POST.get("email")
        password = request.POST.get("password")


        if User.objects.filter(username=email).exists():

            messages.error(
                request,
                "Account already exists"
            )

            return redirect("register")


        user = User.objects.create_user(

            username=email,

            first_name=name,

            email=email,

            password=password
        )


        login(request,user)

        return redirect("home")


    return render(request,"accounts/register.html")


def logout_view(request):

    logout(request)

    return redirect("login")