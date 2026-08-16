from django.shortcuts import render,get_object_or_404,redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Medicine
from django.contrib.auth import authenticate, login,logout
from datetime import date, timedelta

@login_required(login_url='login')
def base(request):
    today = date.today()
    next_date = today + timedelta(days=4)
    medicines = Medicine.objects.filter(user=request.user)

    expiring_soon = medicines.filter(expiry_date__range=[today, next_date]).order_by('expiry_date')

    expired_medicines_count = medicines.filter(expiry_date__lt=today).count()

    medicine_count = medicines.count()

    return render(request, "base.html", {
        'medicines': medicines,
        'expiring_soon': expiring_soon,
        'expired_medicines_count': expired_medicines_count,
        'medicine_count': medicine_count,
    })


def user_login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, f"Welcome back, {username}!")
            return redirect('base')  
        else:
            messages.error(request, "Invalid username or password.")
            return redirect('login')

    return render(request, "login.html")

def user_logout(request):
    logout(request)
    messages.info(request, "You have been logged out.")
    return redirect('login')

@login_required
def add_medicines(request):
    if request.method == "POST":
        name = request.POST.get("name")
        expiry_date = request.POST.get("expiry")
        quantity = request.POST.get("quantity")
        times_per_day = int(request.POST.get("times_per_day"))

        dose_times = []
        for i in range(1, times_per_day + 1):
            dose_times.append(request.POST.get(f"dose_time_{i}"))

        Medicine.objects.create(
            user=request.user,
            name=name,
            expiry_date=expiry_date,
            quantity=quantity,
            times_per_day=times_per_day,
            dose_times=dose_times,
        )
        messages.success(request, "Medicine added successfully!")
        return redirect('all_medicines')
    return render(request, "add_medicines.html")


@login_required
def all_medicines(request):
    medicines = Medicine.objects.filter(user=request.user)
    today = date.today()
    expiring_soon_limit = today + timedelta(days=4)

    context = {
        'medicines': medicines,
        'today': today,
        'expiring_soon_limit': expiring_soon_limit,
    }
    return render(request, 'all_medicines.html', context)


def delete_medicine(request, id):
    medicine = get_object_or_404(Medicine, id=id)
    medicine.delete()
    messages.success(request, f"{medicine.name} deleted successfully!")
    return redirect('all_medicines')

def medicine_taken(request, medicine_id, dose_time):
    medicine = get_object_or_404(
        Medicine,
        id=medicine_id
    )

    today = str(date.today())
    today_taken = medicine.taken_doses.get(today, [])

    # Already taken
    if dose_time in today_taken:
        return render(request, "medicine_confirm.html", {
            "medicine": medicine,
            "dose_time": dose_time,
            "message": "⚠️ This medicine has already been marked as taken.",
            "already_taken": True,
        })

    if request.method == "POST":

        # No quantity remaining
        if medicine.quantity <= 0:
            return render(request, "medicine_confirm.html", {
                "medicine": medicine,
                "dose_time": dose_time,
                "message": "⚠️ No quantity remaining for this medicine.",
                "out_of_stock": True,
            })

        # Reduce quantity
        medicine.quantity -= 1

        # Record this dose as taken
        today_taken.append(dose_time)
        medicine.taken_doses[today] = today_taken

        medicine.save()

        return render(request, "medicine_confirm.html", {
            "medicine": medicine,
            "dose_time": dose_time,
            "message": f"✅ Medicine taken successfully! {medicine.quantity} remaining.",
            "success": True,
        })

    return redirect("medicine_confirm", medicine_id, dose_time)

def medicine_confirm(request, medicine_id, dose_time):
    medicine = get_object_or_404(
        Medicine,
        id=medicine_id
    )

    return render(request, "medicine_confirm.html", {
        "medicine": medicine,
        "dose_time": dose_time,
    })