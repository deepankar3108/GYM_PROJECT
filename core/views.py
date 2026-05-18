from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from datetime import timedelta
from django.db.models import Sum

from .models import Client, Membership, SMSLog, CalorieLog


# =========================
# MOCK SMS SENDER
# =========================
def send_sms_mock(phone, message):
    SMSLog.objects.create(phone=phone, message=message)
    print(f"SMS SENT TO {phone}: {message}")


# =========================
# DASHBOARD / HOME
# =========================
@login_required
def home(request):
    total_clients = Client.objects.count()

    active_memberships = sum(
        1 for m in Membership.objects.all() if m.is_active()
    )

    today = timezone.now().date()
    expiring_soon = Membership.objects.filter(
        end_date__lte=today + timedelta(days=3),
        end_date__gte=today
    ).count()

    context = {
        "total_clients": total_clients,
        "active_memberships": active_memberships,
        "expiring_soon": expiring_soon,
    }

    return render(request, "dashboard.html", context)


# =========================
# CLIENT LIST
# =========================
@login_required
def client_list(request):
    clients = Client.objects.all()
    return render(request, "clients.html", {"clients": clients})


# =========================
# CLIENT DETAIL + CALORIES
# =========================
@login_required
def client_detail(request, id):
    client = get_object_or_404(Client, id=id)

    memberships = Membership.objects.filter(client=client)
    calories = CalorieLog.objects.filter(client=client).order_by("-date")

    today = timezone.now().date()
    daily_total = (
        CalorieLog.objects.filter(client=client, date=today)
        .aggregate(Sum("calories"))["calories__sum"] or 0
    )

    return render(request, "client_detail.html", {
        "client": client,
        "memberships": memberships,
        "calories": calories,
        "daily_total": daily_total,
    })


# =========================
# ADD CALORIES (DB ONLY)
# =========================
@login_required
def add_calories(request, client_id):
    client = get_object_or_404(Client, id=client_id)

    if request.method == "POST":
        food = request.POST.get("food")
        calories = request.POST.get("calories")

        CalorieLog.objects.create(
            client=client,
            food_name=food,
            calories=calories
        )

        messages.success(request, "Calories added successfully")
        return redirect(f"/clients/{client_id}/")

    return render(request, "add_calories.html", {"client": client})


# =========================
# SEND EXPIRY SMS (MOCK)
# =========================
@login_required
def send_expiry_sms(request):
    today = timezone.now().date()

    expiring = Membership.objects.filter(
        end_date__lte=today + timedelta(days=3),
        end_date__gte=today
    )

    count = 0
    for m in expiring:
        if not m.client.phone:
            continue

        message = (
            f"Hi {m.client.name}, your gym membership expires on "
            f"{m.end_date}. Please renew to continue your fitness journey 💪"
        )

        send_sms_mock(m.client.phone, message)
        count += 1

    messages.success(request, f"{count} SMS sent successfully")
    return redirect("/")
