# # sdtc_training/views.py
# from django.shortcuts import render, redirect
# from django.contrib.auth.decorators import login_required
# from accounts.models import Account
#
#
# @login_required
# def dashboard_view(request):
#     """
#     Role-based Dashboard view:
#     - Superuser sees all centers
#     - Regular user sees only their district’s data
#     """
#     user = request.user
#
#     # For superuser (admin) — show everything
#     if user.is_superuser:
#         centers = user.__class__.objects.select_related("center").all()
#         return render(request, "dashboard.html", {
#             "role": "admin",
#             "centers": centers,
#         })
#
#     # For normal user — show only their district
#     if user.center:
#         district = user.center.District
#         return render(request, "dashboard.html", {
#             "role": "user",
#             "district": district,
#             "center_name": user.center.Center_name,
#         })
#     else:
#         # If user has no center assigned, redirect to profile
#         return redirect("accounts:profile")


# # sdtc_training/views.py
# from django.shortcuts import render, redirect
# from django.contrib.auth.decorators import login_required
# from django.db.models import Count
# from django.db.models.functions import ExtractYear
# from centers.models import Center
# from participants.models import Participant
#
#
# @login_required
# def dashboard_view(request):
#     user = request.user
#
#     # ------------------------------------------
#     # CASE 1: SUPERUSER — ALL CENTERS + DROPDOWN
#     # ------------------------------------------
#     if user.is_superuser:
#
#         # dropdown selected center
#         selected_center = request.GET.get("center_id", "all")
#
#         qs = Participant.objects.all()
#         if selected_center != "all":
#             qs = qs.filter(center_id=selected_center)
#
#         # Graph 1: Participants per year
#         participants_per_year = (
#             qs.annotate(year=ExtractYear("created_at"))
#             .values("year")
#             .annotate(total=Count("id"))
#             .order_by("year")
#         )
#         year_labels = [x["year"] for x in participants_per_year]
#         year_values = [x["total"] for x in participants_per_year]
#
#         # Graph 2: Gender distribution
#         gender_data = qs.values("gender").annotate(total=Count("id"))
#         male = sum(g["total"] for g in gender_data if g["gender"] == "Male")
#         female = sum(g["total"] for g in gender_data if g["gender"] == "Female")
#
#         # Graph 3: Course-wise counts
#         course_data = (
#             qs.values("course_id__Course_name")
#             .annotate(total=Count("id"))
#             .order_by("course_id__Course_name")
#         )
#         course_labels = [c["course_id__Course_name"] for c in course_data]
#         course_values = [c["total"] for c in course_data]
#
#         # Graph 4: Employment stats
#         employed = qs.filter(job_status="Employed").count()
#         unemployed = qs.filter(job_status="Unemployed").count()
#
#         centers = Center.objects.all()
#
#         return render(request, "dashboard.html", {
#             "role": "admin",
#             "centers": centers,
#             "selected_center": selected_center,
#
#             # chart data
#             "year_labels": year_labels,
#             "year_values": year_values,
#             "male": male,
#             "female": female,
#             "course_labels": course_labels,
#             "course_values": course_values,
#             "employed": employed,
#             "unemployed": unemployed,
#         })
#
#     # ------------------------------------------
#     # CASE 2: NORMAL USER — SINGLE CENTER ONLY
#     # ------------------------------------------
#     if user.center:
#
#         qs = Participant.objects.filter(center=user.center)
#
#         # SAME charts but only for their center
#         participants_per_year = (
#             qs.annotate(year=ExtractYear("created_at"))
#             .values("year")
#             .annotate(total=Count("id"))
#             .order_by("year")
#         )
#         year_labels = [x["year"] for x in participants_per_year]
#         year_values = [x["total"] for x in participants_per_year]
#
#         gender_data = qs.values("gender").annotate(total=Count("id"))
#         male = sum(g["total"] for g in gender_data if g["gender"] == "Male")
#         female = sum(g["total"] for g in gender_data if g["gender"] == "Female")
#
#         course_data = (
#             qs.values("course_id__Course_name")
#             .annotate(total=Count("id"))
#         )
#         course_labels = [c["course_id__Course_name"] for c in course_data]
#         course_values = [c["total"] for c in course_data]
#
#         employed = qs.filter(job_status="Employed").count()
#         unemployed = qs.filter(job_status="Unemployed").count()
#
#         return render(request, "dashboard.html", {
#             "role": "user",
#             "center_name": user.center.Center_name,
#
#             "year_labels": year_labels,
#             "year_values": year_values,
#             "male": male,
#             "female": female,
#             "course_labels": course_labels,
#             "course_values": course_values,
#             "employed": employed,
#             "unemployed": unemployed,
#         })
#
#     return redirect("accounts:profile")
# sdtc_training/views.py
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.db.models import Count
from django.db.models.functions import ExtractYear
from centers.models import Center
from participants.models import Participant


@login_required
def dashboard_view(request):
    user = request.user

    # ----------------------------------------------------
    # CASE 1: SUPERUSER — ADMIN ROLE
    # ----------------------------------------------------
    if user.is_superuser:

        # Dropdown selection: "all" OR a center_id
        selected_center = request.GET.get("center_id", "all")

        # Base queryset (all participants)
        qs = Participant.objects.all()

        # Filter if a specific center is selected
        if selected_center != "all":
            qs = qs.filter(center_id=selected_center)

        # -------- CHART 1: Participants Per Year --------
        participants_per_year = (
            qs.annotate(year=ExtractYear("created_at"))
              .values("year")
              .annotate(total=Count("id"))
              .order_by("year")
        )

        year_labels = [p["year"] for p in participants_per_year]
        year_values = [p["total"] for p in participants_per_year]

        # -------- CHART 2: Gender Distribution --------
        gender_data = qs.values("gender").annotate(total=Count("id"))
        male = sum(g["total"] for g in gender_data if g["gender"] == "Male")
        female = sum(g["total"] for g in gender_data if g["gender"] == "Female")

        # -------- CHART 3: Course-wise Participants --------
        course_data = (
            qs.values("course_id__Course_name")
              .annotate(total=Count("id"))
              .order_by("course_id__Course_name")
        )

        course_labels = [c["course_id__Course_name"] for c in course_data]
        course_values = [c["total"] for c in course_data]

        # -------- CHART 4: Employment Status --------
        employed = qs.filter(job_status="Employed").count()
        unemployed = qs.filter(job_status="Unemployed").count()

        # Load list of all centers (for dropdown)
        centers = Center.objects.all()

        return render(request, "dashboard.html", {
            "role": "admin",
            "centers": centers,
            "selected_center": selected_center,

            # Charts data
            "year_labels": year_labels,
            "year_values": year_values,
            "male": male,
            "female": female,
            "course_labels": course_labels,
            "course_values": course_values,
            "employed": employed,
            "unemployed": unemployed,
        })


    # ----------------------------------------------------
    # CASE 2: NORMAL USER — ONLY THEIR ASSIGNED CENTER
    # ----------------------------------------------------
    if hasattr(user, "center") and user.center:

        # Filter only this user's center
        qs = Participant.objects.filter(center_id=user.center.id)

        # -------- CHART 1: Participants Per Year --------
        participants_per_year = (
            qs.annotate(year=ExtractYear("created_at"))
              .values("year")
              .annotate(total=Count("id"))
              .order_by("year")
        )

        year_labels = [p["year"] for p in participants_per_year]
        year_values = [p["total"] for p in participants_per_year]

        # -------- CHART 2: Gender Distribution --------
        gender_data = qs.values("gender").annotate(total=Count("id"))
        male = sum(g["total"] for g in gender_data if g["gender"] == "Male")
        female = sum(g["total"] for g in gender_data if g["gender"] == "Female")

        # -------- CHART 3: Course-wise Participants --------
        course_data = (
            qs.values("course_id__Course_name")
              .annotate(total=Count("id"))
        )

        course_labels = [c["course_id__Course_name"] for c in course_data]
        course_values = [c["total"] for c in course_data]

        # -------- CHART 4: Employment Status --------
        employed = qs.filter(job_status="Employed").count()
        unemployed = qs.filter(job_status="Unemployed").count()

        return render(request, "dashboard.html", {
            "role": "user",
            "center_name": user.center.Center_name,

            # Charts data
            "year_labels": year_labels,
            "year_values": year_values,
            "male": male,
            "female": female,
            "course_labels": course_labels,
            "course_values": course_values,
            "employed": employed,
            "unemployed": unemployed,
        })


    # No center assigned → redirect
    return redirect("accounts:profile")
