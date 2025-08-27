from django.shortcuts import render

# Create your views here.
def index(request):
    return render(request, 'documentation/index.html')

def login_doc(request):
    return render(request, 'documentation/login.html')

def logout_doc(request):
    return render(request, 'documentation/logout.html')

def register_doc(request):
    return render(request, 'documentation/register.html')

def user_doc(request):
    return render(request, 'documentation/user.html')

def pass_reset_doc(request):
    return render(request, 'documentation/password_reset.html')

def pass_reset_confirm_doc(request):
    return render(request, 'documentation/password_reset_confirm.html')

def pass_change_doc(request):
    return render(request, 'documentation/password_change.html')
