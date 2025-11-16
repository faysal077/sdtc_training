from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import ListView, DetailView, UpdateView, CreateView, DeleteView
from django.urls import reverse_lazy, reverse
from django.http import JsonResponse
from django.template.loader import render_to_string
from django.views import View
from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from django.urls import reverse
from batches.models import Batch
from .models import Participant, JobHistory
from .forms import ParticipantForm, JobHistoryForm
from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.template.loader import render_to_string
from .models import Participant
from .forms import ParticipantForm
from batches.models import Batch

# --------------------------
# Participant List & Detail
# --------------------------
# views.py
class ParticipantListView(ListView):
    model = Participant
    template_name = "participants/participant_list.html"
    context_object_name = "participants"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        batch = get_object_or_404(Batch, pk=self.kwargs['pk'])
        context['batch'] = batch
        return context

    def get_queryset(self):
        batch = get_object_or_404(Batch, pk=self.kwargs['pk'])
        return Participant.objects.filter(batch=batch).order_by("-id")



class ParticipantDetailView(DetailView):
    model = Participant
    template_name = "participants/participant_detail.html"
    context_object_name = "participant"


class ParticipantUpdateView(UpdateView):
    model = Participant
    form_class = ParticipantForm
    template_name = "participants/participant_form.html"
    success_url = reverse_lazy("participants:participant_list")


# --------------------------
# AJAX: Add Participant Modal
# --------------------------


def participant_add_ajax(request, batch_id):
    batch = get_object_or_404(Batch, id=batch_id)

    if request.method == "POST":
        form = ParticipantForm(request.POST)
        if form.is_valid():
            participant = form.save(commit=False)
            participant.batch_id = batch
            participant.course_id = batch.Course_id
            participant.center_id = batch.Center_id
            participant.save()

            participants = Participant.objects.filter(batch_id=batch)
            html = render_to_string(
                "participants/participant_list.html",
                {"participants": participants, "batch": batch},
                request=request
            )
            return JsonResponse({"success": True, "html": html})
        else:
            return JsonResponse({
                "success": False,
                "errors": form.errors,
            })

    else:
        form = ParticipantForm(initial={
            "batch_id": batch.id,
            "course_id": batch.Course_id.id,
            "center_id": batch.Center_id.id,
        })
        return render(request, "participants/participant_form_ajax.html", {
            "form": form,
            "batch": batch
        })






# --------------------------
# Job History (placeholder)
# --------------------------
class JobHistoryListView(View):
    template_name = "participants/job_history_list.html"

    def get(self, request, participant_id):
        participant = get_object_or_404(Participant, pk=participant_id)
        histories = participant.job_histories.order_by("-start_date")

        return render(request, self.template_name, {
            "participant": participant,
            "histories": histories
        })


class JobHistoryCreateView(CreateView):
    model = JobHistory
    form_class = JobHistoryForm
    template_name = "participants/job_history_form.html"

    def form_valid(self, form):
        participant_id = self.kwargs["participant_id"]
        participant = get_object_or_404(Participant, pk=participant_id)

        form.instance.participant = participant

        # If AJAX request -> return JSON instead of redirect
        if self.request.headers.get("X-Requested-With") == "XMLHttpRequest":
            instance = form.save()
            return JsonResponse({"success": True})

        return super().form_valid(form)

    def form_invalid(self, form):
        # Return AJAX errors
        if self.request.headers.get("X-Requested-With") == "XMLHttpRequest":
            return JsonResponse({"success": False, "errors": form.errors}, status=400)

        return super().form_invalid(form)

    def get_success_url(self):
        return reverse("participants:job_history", kwargs={"participant_id": self.kwargs["participant_id"]})

class JobHistoryUpdateView(UpdateView):
    model = JobHistory
    form_class = JobHistoryForm
    template_name = "participants/job_history_form.html"

    def get_success_url(self):
        return reverse("participants:job_history", kwargs={"participant_id": self.object.participant.id})


class JobHistoryDeleteView(DeleteView):
    model = JobHistory
    template_name = "participants/job_history_confirm_delete.html"

    def get_success_url(self):
        return reverse("participants:job_history", kwargs={"participant_id": self.object.participant.id})


# --------------------------
# Toggle Employment Status
# --------------------------
def toggle_employment_status(request, pk):
    participant = get_object_or_404(Participant, pk=pk)
    participant.job_status = "Employed" if participant.job_status != "Employed" else "Unemployed"
    participant.save()
    if request.headers.get("x-requested-with") == "XMLHttpRequest":
        return JsonResponse({"status": participant.job_status})
    return redirect("participants:participant_detail", pk=pk)
