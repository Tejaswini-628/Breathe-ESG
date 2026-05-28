from django.contrib import admin
from .models import *

admin.site.register(Organization)
admin.site.register(DataSource)
admin.site.register(RawData)
admin.site.register(NormalizedRecord)
admin.site.register(ReviewState)
admin.site.register(AuditLog)