from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from deep_translator import GoogleTranslator
from .models import Translation
from django.contrib.auth.forms import UserCreationForm

# Home view – requires login
@login_required
def home(request):
    translated_text = ""
    if request.method == "POST":
        text = request.POST.get("translate")
        lang = request.POST.get("language").lower()

        lang_map = {
            "hindi": "hi",
            "kannada": "kn",
            "tamil": "ta",
        }

        try:
            translated_text = GoogleTranslator(source='auto', target=lang_map[lang]).translate(text)

            # Save translation to DB
            Translation.objects.create(
                user=request.user, 
                original_text=text,
                translated_text=translated_text,
                language=lang
            )

        except Exception as e:
            translated_text = f"Error: {e}"

    # Get last 10 translations from DB
    history = Translation.objects.filter(user=request.user).order_by('-date_created')[:10]


    return render(request, "main/index.html", {
        "translated": translated_text,
        "history": history
    })


# Login view
def user_login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, "Invalid username or password")

    return render(request, "main/login.html")


# Logout view
def user_logout(request):
    logout(request)
    return redirect('login')

from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.shortcuts import render, redirect

def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  # Log the user in after signup
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'main/signup.html', {'form': form})

def translate_view(request):
    translated = None
    language = None
    if request.method == "POST":
        language = request.POST.get("language")
        # your translation logic here
        translated = "some translated text"

    return render(request, "template.html", {
        "translated": translated,
        "language": language,
    })
