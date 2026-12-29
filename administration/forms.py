from django import forms

from distributors.models import Distributor
from enquiries.models import Enquiry


class EnquiryStatusForm(forms.ModelForm):
    """Allows PIMS administrators to update enquiry workflow status."""

    class Meta:
        model = Enquiry
        fields = ["status"]


class DistributorStatusForm(forms.ModelForm):
    """Allows PIMS administrators to approve or suspend distributor records."""

    class Meta:
        model = Distributor
        fields = ["status"]
