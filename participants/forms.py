from django import forms
from .models import Participant, JobHistory
from django import forms
from .models import Participant
from django import forms
from .models import Participant

class ParticipantForm(forms.ModelForm):
    class Meta:
        model = Participant
        fields = "__all__"
        widgets = {
            "date_of_birth": forms.DateInput(
                attrs={
                    "type": "date",
                    "class": "form-control",
                    "placeholder": "Select Date of Birth",
                }
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # ✅ Make these fields read-only or hidden
        for field in ["center_id", "course_id", "batch_id"]:
            self.fields[field].widget.attrs["readonly"] = True
            self.fields[field].widget.attrs["class"] = "form-control bg-light"


class JobHistoryForm(forms.ModelForm):
    class Meta:
        model = JobHistory
        fields = ["company_name", "designation", "start_date", "end_date", "currently_employed"]
        widgets = {
            "start_date": forms.DateInput(attrs={"type": "date"}),
            "end_date": forms.DateInput(attrs={"type": "date"}),
        }
