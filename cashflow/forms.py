from django import forms
from .models import (
    CashFlowRecord,
    Status,
    OperationType,
    Category,
    SubCategory
)


# =========================
# CASH FLOW FORM
# =========================
class CashFlowRecordForm(forms.ModelForm):
    class Meta:
        model = CashFlowRecord
        fields = [
            "created_at",
            "status",
            "operation_type",
            "category",
            "subcategory",
            "amount",
            "comment"
        ]
        widgets = {
            "created_at": forms.DateInput(
                attrs={"type": "date", "class": "form-control"}
            ),
            "status": forms.Select(attrs={"class": "form-control"}),
            "operation_type": forms.Select(attrs={"class": "form-control"}),
            "category": forms.Select(attrs={"class": "form-control"}),
            "subcategory": forms.Select(attrs={"class": "form-control"}),
            "amount": forms.NumberInput(attrs={"class": "form-control"}),
            "comment": forms.Textarea(attrs={"class": "form-control", "rows": 3}),
        }

    def clean(self):
        cleaned_data = super().clean()

        operation_type = cleaned_data.get("operation_type")
        category = cleaned_data.get("category")
        subcategory = cleaned_data.get("subcategory")

        # проверка: категория принадлежит типу
        if category and operation_type:
            if category.operation_type_id != operation_type.id:
                raise forms.ValidationError(
                    "Категория не принадлежит выбранному типу."
                )

        # проверка: подкатегория принадлежит категории
        if subcategory and category:
            if subcategory.category_id != category.id:
                raise forms.ValidationError(
                    "Подкатегория не принадлежит выбранной категории."
                )

        return cleaned_data


# =========================
# SIMPLE CRUD FOR DICTIONARIES
# =========================

class StatusForm(forms.ModelForm):
    class Meta:
        model = Status
        fields = ["name"]
        widgets = {
            "name": forms.TextInput(attrs={"class": "form-control"})
        }


class OperationTypeForm(forms.ModelForm):
    class Meta:
        model = OperationType
        fields = ["name"]
        widgets = {
            "name": forms.TextInput(attrs={"class": "form-control"})
        }


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ["name", "operation_type"]
        widgets = {
            "name": forms.TextInput(attrs={"class": "form-control"}),
            "operation_type": forms.Select(attrs={"class": "form-control"}),
        }


class SubCategoryForm(forms.ModelForm):
    class Meta:
        model = SubCategory
        fields = ["name", "category"]
        widgets = {
            "name": forms.TextInput(attrs={"class": "form-control"}),
            "category": forms.Select(attrs={"class": "form-control"}),
        }
