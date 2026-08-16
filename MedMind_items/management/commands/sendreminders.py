import threading
import time
from django.utils import timezone
from MedMind_items.models import Medicine
from MedMind_items.notification import send_medicine_email

def check_medicine_reminders():
    while True:
        now = timezone.localtime().strftime("%H:%M")
        medicines = Medicine.objects.all()
        for med in medicines:
            if med.dose_times and now in med.dose_times:
                print(f"Sending email for {med.name}")
                try:
                    send_medicine_email(med.user, med, now)
                except Exception as e:
                    print("Error sending email:", e)
        time.sleep(60)
 

def start_reminder_thread():
    thread = threading.Thread(target=check_medicine_reminders, daemon=True)
    thread.start()