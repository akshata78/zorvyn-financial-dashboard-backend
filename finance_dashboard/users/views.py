from django.shortcuts import render, redirect
from django.contrib.auth import get_user_model, authenticate, login, logout
from django.contrib.auth.hashers import make_password

User = get_user_model()


def register_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        
        password = request.POST.get("password")
        role = request.POST.get("role", "viewer")

        
        if User.objects.filter(username=username).exists():
            return render(request, "register.html", {
                "error": "Username already exists"
            })

        User.objects.create(
            username=username,
            
            password=make_password(password),
            role="viewer",
            is_active = True
        )

        return redirect("login")

    return render(request, "register.html")




def home_view(request):
    return redirect('login')


def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None and user.is_active:
            login(request, user)
            return redirect("dashboard")

        elif user is not None and not user.is_active:
            return render(request, "login.html", {
                "error": "Your account is inactive. Please contact admin."
            })

       
        return render(request, "login.html", {
            "error": "Invalid username or password."
        })

    return render(request, "login.html")

def logout_view(request):
    logout(request)
    return redirect("login")