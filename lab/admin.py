from django.contrib import admin
from lab.models import User,UserConfirmation,Book

admin.site.register([User,UserConfirmation,Book])
