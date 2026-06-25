from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.contrib import messages
from .models import (
    Status,
    OperationType,
    Category,
    SubCategory,
    CashFlowRecord
)
from .forms import (
    StatusForm,
    OperationTypeForm,
    CategoryForm,
    SubCategoryForm,
    CashFlowRecordForm
)


# =====================================================
# CASH FLOW RECORDS (основная сущность)
# =====================================================

def records_list(request):
    records = CashFlowRecord.objects.select_related(
        "status", "operation_type", "category", "subcategory"
    ).all()

    # =========================
    # FILTERS
    # =========================
    start_date = request.GET.get("start_date")
    end_date = request.GET.get("end_date")

    status = request.GET.get("status")
    operation_type = request.GET.get("type")
    category = request.GET.get("category")
    subcategory = request.GET.get("subcategory")

    if start_date:
        records = records.filter(created_at__gte=start_date)

    if end_date:
        records = records.filter(created_at__lte=end_date)

    if status:
        records = records.filter(status_id=status)

    if operation_type:
        records = records.filter(operation_type_id=operation_type)

    if category:
        records = records.filter(category_id=category)

    if subcategory:
        records = records.filter(subcategory_id=subcategory)

    context = {
        "records": records,

        # для фильтров (чтобы не ломать UI)
        "statuses": Status.objects.all(),
        "types": OperationType.objects.all(),
        "categories": Category.objects.all(),
        "subcategories": SubCategory.objects.all(),
    }

    return render(request, "records/list.html", context)


def record_create(request):
    form = CashFlowRecordForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect("records_list")

    return render(request, "records/form.html", {"form": form})


def record_edit(request, pk):
    record = get_object_or_404(CashFlowRecord, pk=pk)
    form = CashFlowRecordForm(request.POST or None, instance=record)

    if form.is_valid():
        form.save()
        return redirect("records_list")

    return render(request, "records/form.html", {"form": form})


def record_delete(request, pk):
    record = get_object_or_404(CashFlowRecord, pk=pk)

    if request.method == "POST":
        record.delete()
        messages.success(request, "Запись удалена")
        return redirect("records_list")

    return render(request, "records/delete.html", {"record": record})


# =====================================================
# STATUS
# =====================================================

def status_list(request):
    items = Status.objects.all()
    return render(request, "status/list.html", {"items": items})


def status_create(request):
    form = StatusForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect("status_list")
    return render(request, "status/form.html", {"form": form})


def status_edit(request, pk):
    obj = get_object_or_404(Status, pk=pk)
    form = StatusForm(request.POST or None, instance=obj)
    if form.is_valid():
        form.save()
        return redirect("status_list")
    return render(request, "status/form.html", {"form": form})


def status_delete(request, pk):
    obj = get_object_or_404(Status, pk=pk)

    has_records = CashFlowRecord.objects.filter(status=obj).exists()

    if has_records:
        messages.error(request, "Нельзя удалить статус: есть связанные записи")
        return redirect("status_list")

    obj.delete()
    return redirect("status_list")


# =====================================================
# OPERATION TYPE
# =====================================================

def type_list(request):
    items = OperationType.objects.all()
    return render(request, "type/list.html", {"items": items})


def type_create(request):
    form = OperationTypeForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect("type_list")
    return render(request, "type/form.html", {"form": form})


def type_edit(request, pk):
    obj = get_object_or_404(OperationType, pk=pk)
    form = OperationTypeForm(request.POST or None, instance=obj)
    if form.is_valid():
        form.save()
        return redirect("type_list")
    return render(request, "type/form.html", {"form": form})


def type_delete(request, pk):
    obj = get_object_or_404(OperationType, pk=pk)

    has_categories = Category.objects.filter(operation_type=obj).exists()
    has_records = CashFlowRecord.objects.filter(operation_type=obj).exists()

    if has_categories or has_records:
        messages.error(request, "Нельзя удалить тип: есть связанные записи")
        return redirect("type_list")

    obj.delete()
    return redirect("type_list")


# =====================================================
# CATEGORY
# =====================================================

def category_list(request):
    items = Category.objects.select_related("operation_type").all()
    return render(request, "category/list.html", {"items": items})


def category_create(request):
    form = CategoryForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect("category_list")
    return render(request, "category/form.html", {"form": form})


def category_edit(request, pk):
    obj = get_object_or_404(Category, pk=pk)
    form = CategoryForm(request.POST or None, instance=obj)
    if form.is_valid():
        form.save()
        return redirect("category_list")
    return render(request, "category/form.html", {"form": form})


def category_delete(request, pk):
    obj = get_object_or_404(Category, pk=pk)

    has_subcategories = SubCategory.objects.filter(category=obj).exists()
    has_records = CashFlowRecord.objects.filter(category=obj).exists()

    if has_subcategories or has_records:
        messages.error(request, "Нельзя удалить категорию: есть связанные записи")
        return redirect("category_list")

    obj.delete()
    return redirect("category_list")


# =====================================================
# SUBCATEGORY
# =====================================================

def subcategory_list(request):
    items = SubCategory.objects.select_related("category").all()
    return render(request, "subcategory/list.html", {"items": items})


def subcategory_create(request):
    form = SubCategoryForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect("subcategory_list")
    return render(request, "subcategory/form.html", {"form": form})


def subcategory_edit(request, pk):
    obj = get_object_or_404(SubCategory, pk=pk)
    form = SubCategoryForm(request.POST or None, instance=obj)
    if form.is_valid():
        form.save()
        return redirect("subcategory_list")
    return render(request, "subcategory/form.html", {"form": form})


def subcategory_delete(request, pk):
    obj = get_object_or_404(SubCategory, pk=pk)

    has_records = CashFlowRecord.objects.filter(subcategory=obj).exists()

    if has_records:
        messages.error(request, "Нельзя удалить подкатегорию: есть связанные записи")
        return redirect("subcategory_list")

    obj.delete()
    return redirect("subcategory_list")


def get_categories(request):
    type_id = request.GET.get("type_id")
    categories = Category.objects.filter(operation_type_id=type_id)

    data = list(categories.values("id", "name"))
    return JsonResponse(data, safe=False)


def get_subcategories(request):
    category_id = request.GET.get("category_id")
    subcategories = SubCategory.objects.filter(category_id=category_id)

    data = list(subcategories.values("id", "name"))
    return JsonResponse(data, safe=False)
