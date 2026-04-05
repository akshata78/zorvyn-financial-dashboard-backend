from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views
from .views import FinancialRecordViewSet, DashboardSummaryAPIView, dashboard_view,records_list_view, add_record_view, delete_record_view, update_record_view, manage_users_view, update_user_view


router = DefaultRouter()
router.register(r"records", FinancialRecordViewSet, basename="records")
urlpatterns = [
    path("", include(router.urls)),
    path("dashboard/summary/", DashboardSummaryAPIView.as_view(), name="dashboard-summary"),
    path("dashboard/", dashboard_view, name="dashboard"),
    path("records-list/", records_list_view, name="records-list"),
    path("add-record/", add_record_view, name="add-record"),
    path("delete-record/<int:record_id>/", delete_record_view, name="delete-record"),
    path("update-record/<int:record_id>/", update_record_view, name="update-record"),
    path("manage-users/", views.manage_users_view, name="manage-users"),
    path("update-user/<int:user_id>/", views.update_user_view, name="update-user"),
    
]