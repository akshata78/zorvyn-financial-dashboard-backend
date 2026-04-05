from rest_framework import viewsets
from rest_framework.viewsets import ModelViewSet
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.filters import SearchFilter, OrderingFilter

from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Sum
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required

from .models import FinancialRecord
from .serializers import FinancialRecordSerializer
from .permissions import RoleBasedRecordPermission

from django.contrib import messages
from users.models import User
from django.db.models.functions import TruncMonth

from django.db.models import Sum
import matplotlib
matplotlib.use('Agg')

import matplotlib.pyplot as plt
import io
import base64

class FinancialRecordViewSet(ModelViewSet):
    serializer_class = FinancialRecordSerializer
    permission_classes = [RoleBasedRecordPermission]

    filter_backends = [
        DjangoFilterBackend,
        SearchFilter,
        OrderingFilter
    ]

    filterset_fields = ['type', 'category']
    search_fields = ['category', 'notes']
    ordering_fields = ['amount', 'created_at', 'date']

    def get_queryset(self):
        user = self.request.user

        if user.role == "viewer":
            return FinancialRecord.objects.filter(
                created_by=user
            )

        return FinancialRecord.objects.all()

class DashboardSummaryAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        if request.user.role not in ["admin", "analyst"]:
            return Response(
                {"message": "Access denied"},
                status=403
            )

        records = FinancialRecord.objects.all()

        total_records = records.count()

        total_revenue = records.filter(
            type="income"
        ).aggregate(total=Sum("amount"))["total"] or 0

        total_expense = records.filter(
            type="expense"
        ).aggregate(total=Sum("amount"))["total"] or 0

        net_profit = total_revenue - total_expense

        recent_records = records.order_by("-created_at")[:5].count()

        return Response({
            "total_records": total_records,
            "total_revenue": total_revenue,
            "total_expense": total_expense,
            "net_profit": net_profit,
            "recent_records": recent_records
        })


@login_required
def dashboard_view(request):
    records = FinancialRecord.objects.all()

    total_records = records.count()

    total_revenue = records.filter(
        type="income"
    ).aggregate(total=Sum("amount"))["total"] or 0

    total_expense = records.filter(
        type="expense"
    ).aggregate(total=Sum("amount"))["total"] or 0

    net_profit = total_revenue - total_expense
    category_totals = (
    records.values("category")
    .annotate(total=Sum("amount"))
    .order_by("-total")
)

    monthly_trends = (
    records.annotate(month=TruncMonth("date"))
    .values("month")
    .annotate(total=Sum("amount"))
    .order_by("month")
)

    
    if request.user.role == "viewer":
        recent_records = None
    else:
        recent_records = records.order_by("-created_at")[:5]

    
    fig, ax = plt.subplots(figsize=(5, 3))
    ax.bar(["Revenue", "Expense"], [total_revenue, total_expense])
    ax.set_title("Financial Insights")
    ax.set_ylabel("Amount (₹)")

    buffer = io.BytesIO()
    plt.tight_layout()
    plt.savefig(buffer, format="png")
    buffer.seek(0)

    graph = base64.b64encode(buffer.getvalue()).decode("utf-8")
    buffer.close()
    plt.close()

    context = {
        "total_records": total_records,
        "total_revenue": total_revenue,
        "total_expense": total_expense,
        "net_profit": net_profit,
        "recent_records": recent_records,
        "category_totals": category_totals,
        "monthly_trends": monthly_trends,
        "graph": graph
    }

    return render(request, "dashboard.html", context)


@login_required
def manage_users_view(request):
    if request.user.role != "admin":
        return redirect("dashboard")

    users = User.objects.all().order_by("id")

    context = {
        "users": users
    }

    return render(request, "manage_users.html", context)


@login_required
def update_user_view(request, user_id):
    if request.user.role != "admin":
        return redirect("dashboard")

    user = get_object_or_404(User, id=user_id)

    if request.method == "POST":
        role = request.POST.get("role")
        status = request.POST.get("is_active")

        
        if user == request.user and status == "false":
            messages.error(request, "You cannot deactivate yourself.")
            return redirect("manage-users")

        if role in ["admin", "analyst", "viewer"]:
            user.role = role

        user.is_active = True if status == "true" else False
        user.save()

        messages.success(request, "User updated successfully.")

    return redirect("manage-users")

@login_required
def records_list_view(request):
    if request.user.role == "viewer":
        return redirect("dashboard")

    records = FinancialRecord.objects.all().order_by("-created_at")

    
    record_type = request.GET.get("type")
    category = request.GET.get("category")
    date = request.GET.get("date")

   
    if record_type and record_type.strip():
        records = records.filter(type=record_type)

    if category and category.strip():
        records = records.filter(category__icontains=category)

    if date and date.strip():
        records = records.filter(date=date)

    return render(request, "records_list.html", {
        "records": records
    })



@login_required
def add_record_view(request):
    if request.user.role != "admin":
        return redirect("dashboard")
    if request.method == "POST":
        FinancialRecord.objects.create(
            amount=request.POST.get("amount"),
            type=request.POST.get("type"),
            category=request.POST.get("category"),
            date=request.POST.get("date"),
            notes=request.POST.get("notes"),
            created_by=request.user
        )

        return redirect("records-list")

    return render(request, "add_record.html")


@login_required
def delete_record_view(request, record_id):
    if request.user.role != "admin":
        return redirect("dashboard")
    record = FinancialRecord.objects.get(
        id=record_id,
        created_by=request.user
    )

    record.delete()

    return redirect("records-list")





@login_required
def update_record_view(request, record_id):
    if request.user.role != "admin":
        return redirect("dashboard")

    record = get_object_or_404(
        FinancialRecord,
        id=record_id
    )

    if request.method == "POST":
        record.amount = request.POST.get("amount")
        record.type = request.POST.get("type")
        record.category = request.POST.get("category")
        record.date = request.POST.get("date")
        record.notes = request.POST.get("notes")
        record.save()

        return redirect("records-list")

    return render(request, "update_record.html", {
        "record": record
    })