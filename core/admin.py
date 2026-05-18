from django.contrib import admin
from .models import Client, Membership
from .models import SMSLog
from .models import CalorieLog

admin.site.register(CalorieLog)
admin.site.register(SMSLog)
admin.site.register(Client)
admin.site.register(Membership)

