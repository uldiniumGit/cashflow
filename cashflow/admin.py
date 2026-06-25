from django.contrib import admin

from .models import (
    Status,
    OperationType,
    Category,
    SubCategory,
    CashFlowRecord
)

admin.site.register(Status)
admin.site.register(OperationType)
admin.site.register(Category)
admin.site.register(SubCategory)
admin.site.register(CashFlowRecord)
