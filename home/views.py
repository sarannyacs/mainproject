from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import *
from django.contrib.auth.models import User
from django.utils import timezone
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import EcoSuggestion










# --------------------------
# HOME PAGES
# --------------------------

def index(request):
    return render(request, 'index.html')

def admin_home(request):
    suggestions = EcoSuggestion.objects.all().order_by('-id')
    return render(request, 'admin_home.html', {'suggestions': suggestions})

def student_home(request):
    return render(request, 'student_home.html')


# --------------------------
# LOGIN & REGISTER
# --------------------------

ADMIN_EMAIL = 'admin@gmail.com'
ADMIN_PWD = 'admin123'

def login_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        pwd = request.POST.get('password')

        if email == ADMIN_EMAIL and pwd == ADMIN_PWD:
            request.session['role'] = 'admin'
            request.session['email'] = email
            return redirect('admin_home')

        user = Student.objects.filter(email=email, password=pwd).first()

        if user:
            request.session['role'] = 'student'
            request.session['student_id'] = user.id
            request.session['email'] = user.email
            return redirect('student_home')

        messages.error(request, "Invalid login credentials")
        return render(request, 'login.html')

    return render(request, 'login.html')


def logout_view(request):
    request.session.flush()
    return redirect('login_view')

def reg_view(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        mobile = request.POST.get('mobile')
        password = request.POST.get('password')

        if Student.objects.filter(email=email).exists():
            messages.error(request, "Email already registered")
            return render(request, 'reg.html')

        Student.objects.create(
            name=name,
            email=email,
            mobile=mobile,
            password=password
        )
        messages.success(request, "Registration successful! Please login.")
        return redirect('login_view')

    return render(request, 'reg.html')
# --------------------------
# STUDENT — Submit Suggestion
# --------------------------

@login_required
def student_submit_idea(request):
    if request.method == "POST":
        # Get student object linked to the logged-in user
        student = Student.objects.get(user=request.user)

        title = request.POST.get("title")
        description = request.POST.get("description")

        EcoSuggestion.objects.create(
            student=student,
            title=title,
            description=description
        )

        return redirect("student_home")   # Change if needed

    return render(request, "submit_idea.html")



        # Get Student instance for the logged-in user


#  def submit_suggestion(request):
#      if 'student_id' not in request.session:
#         return redirect('login_view')

#     # if request.method == "POST":
#     #     title = request.POST.get('title')
#     #     desc = request.POST.get('description')
#     #     category = request.POST.get('category')

#     #     student = Student.objects.get(id=request.session['student_id'])

#     #     EcoSuggestion.objects.create(
#     #         student=student,
#     #         title=title,
#     #         description=desc,
#     #         category=category,
#     #         status="Pending"
#     #   )
#         messages.success(request, "Suggestion submitted successfully!")
#        return redirect('student_home')

#      return render(request, 'submit_suggestion.html')


# --------------------------
# STUDENT — View All Suggestions
# --------------------------

def view_suggestions(request):
    suggestions = EcoSuggestion.objects.filter(status="Approved")
    return render(request, 'view_suggestions.html', {'suggestions': suggestions})

def suggestion_manage(request):
    suggestions = EcoSuggestion.objects.all().order_by('-date_created')
    return render(request, 'suggestion_manage.html', {'suggestions': suggestions})



# --------------------------
# STUDENT — Vote on Suggestions
# --------------------------

def vote(request, sug_id):
    if 'student_id' not in request.session:
        return redirect('login_view')

    suggestion = EcoSuggestion.objects.get(id=sug_id)
    student = Student.objects.get(id=request.session['student_id'])

    # Prevent double voting
    if Vote.objects.filter(student=student, suggestion=suggestion).exists():
        messages.warning(request, "You already voted!")
        return redirect('view_suggestions')

    Vote.objects.create(
        student=student,
        suggestion=suggestion
    )

    suggestion.votes += 1
    suggestion.save()

    messages.success(request, "Vote added!")
    return redirect('view_suggestions')


# --------------------------
# STUDENT — Track Suggestion Status
# --------------------------

def my_suggestions(request):
    if 'student_id' not in request.session:
        return redirect('login_view')

    student = Student.objects.get(id=request.session['student_id'])
    suggestions = EcoSuggestion.objects.filter(student=student)

    return render(request, 'my_suggestions.html', {'suggestions': suggestions})


# --------------------------
# ADMIN — Manage Suggestions
# --------------------------

def update_status(request, sug_id, status):
    suggestion = EcoSuggestion.objects.get(id=sug_id)
    suggestion.status = status
    suggestion.save()
    return redirect('admin_home')


# --------------------------
# ADMIN — Leaderboard
# --------------------------

def leaderboard(request):
    leaders = EcoSuggestion.objects.filter(status="Approved").order_by('-votes')
    return render(request, 'leaderboard.html', {'leaders': leaders})

def leaderboard_admin(request):
    suggestions = EcoSuggestion.objects.all().order_by('-votes')
    return render(request, 'leaderboard_admin.html', {'suggestions': suggestions})

def announcement_admin(request):
    announ = Announ_tbl.objects.all().order_by('-id')
    return render(request, 'announcement_admin.html', {'announ': announ})

def add_announcement(request):
    if request.method == 'POST':
        date = request.POST.get('date')
        title = request.POST.get('title')
        description = request.POST.get('description')

        Announ_tbl.objects.create(
            dates=date,
            title=title,
            des=description
        )
        return redirect('announcement_admin')

    return render(request, 'add_announcement.html')


def edit_announcement(request, id):
    announ = Announ_tbl.objects.get(id=id)

    if request.method == 'POST':
        announ.dates = request.POST.get('date')
        announ.title = request.POST.get('title')
        announ.des = request.POST.get('description')
        announ.save()
        return redirect('announcement_admin')

    return render(request, 'edit_announcement.html', {'announ': announ})


def delete_announcement(request, id):
    announ = Announ_tbl.objects.get(id=id)
    announ.delete()
    return redirect('announcement_admin')


def announcement(request):
    announ = Announ_tbl.objects.all().order_by('-id')
    return render(request, 'announcement.html', {'announ': announ})




def suggestion_manage(request):
    suggestions = EcoSuggestion.objects.all().order_by('created_at')
    return render(request, 'suggestion_manage.html', {'suggestions': suggestions})


def suggestion_update_status(request, id):
    sug = get_object_or_404(EcoSuggestion, id=id)

    # Cycle through statuses
    if sug.status == "Pending":
        sug.status = "Approved"
    elif sug.status == "Approved":
        sug.status = "Implemented"
    elif sug.status == "Implemented":
        sug.status = "Rejected"
    else:
        sug.status = "Pending"

    sug.save()
    return redirect('suggestion_manage')


def suggestion_delete(request, id):
    sug = get_object_or_404(EcoSuggestion, id=id)
    sug.delete()
    return redirect('suggestion_manage')


def student_add_suggestion(request):
    if request.method == "POST":
        name = request.POST['user_name']
        desc = request.POST['description']

        EcoSuggestion.objects.create(
            user_name=name,
            description=desc,
            status="Pending",
            votes=0,
            date=timezone.now().strftime("%Y-%m-%d")
        )
        return redirect('student_home')

    return render(request, 'student_suggestion_form.html')

def vote_suggestion(request, id):
    sug = EcoSuggestion.objects.get(id=id)
    sug.votes += 1
    sug.save()
    return redirect('student_add_suggestions')



def student_submit_idea(request):
    if request.method == "POST":
        title = request.POST.get("title")
        description = request.POST.get("description")

        EcoSuggestion.objects.create(
            student=request.user,
            title=title,
            description=description
        )

        return render(request, 'student_submit_idea.html', {
            "message": "Your suggestion has been submitted successfully!"
        })

    return render(request, 'student_submit_idea.html')



def student_view_ideas(request):
    ideas = EcoSuggestion.objects.filter(status='Approved').order_by('-votes', '-created_at')
    return render(request, 'student_view_ideas.html', {'ideas': ideas})

def my_ideas(request):
    user = request.user
    my_ideas = EcoSuggestion.objects.filter(student=user).order_by('-created_at')
    return render(request, 'my_ideas.html', {'my_ideas': my_ideas})
    
def suggestion_detail(request, id):
    idea = get_object_or_404(EcoSuggestion, id=id)
    return render(request, 'suggestion_detail.html', {'idea': idea})



