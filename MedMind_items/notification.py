from django.core.mail import EmailMultiAlternatives
from django.conf import settings
from django.urls import reverse


def send_medicine_email(user, medicine, dose_time):

    subject = f"Medicine Reminder: {medicine.name}"

    confirmation_url = (
        "http://127.0.0.1:8000"
        + reverse(
            "medicine_confirm",
            args=[medicine.id, dose_time]
        )
    )

    text_message = f"""
Hello {user.username},

This is your reminder to take your medicine.

Medicine: {medicine.name}
Time: {dose_time}

Click the link below to confirm that you have taken your medicine:

{confirmation_url}

Stay healthy!
Your MedMind Assistant
"""

    html_message = f"""
<html>
<body>

    <h2>💊 Medicine Reminder</h2>

    <p>Hello <strong>{user.username}</strong>,</p>

    <p>This is your reminder to take your medicine.</p>

    <p>
        <strong>Medicine:</strong> {medicine.name}<br>
        <strong>Time:</strong> {dose_time}<br>
        <strong>Remaining:</strong> {medicine.quantity}
    </p>

    <p>Have you taken your medicine?</p>

    <a href="{confirmation_url}"
       style="
           background-color:#28a745;
           color:white;
           padding:12px 20px;
           text-decoration:none;
           border-radius:5px;
           display:inline-block;
           font-weight:bold;
       ">
        💊 Medicine Taken
    </a>

    <p>Stay healthy!</p>

    <p>Your MedMind Assistant</p>

</body>
</html>
"""

    email = EmailMultiAlternatives(
        subject=subject,
        body=text_message,
        from_email=settings.EMAIL_HOST_USER,
        to=[user.email],
    )

    email.attach_alternative(html_message, "text/html")
    email.send(fail_silently=False)