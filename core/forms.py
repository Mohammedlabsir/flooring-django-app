from django import forms
from .models import Project


class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = ["client_name", "phone", "email", "service", "sqft", "price", "status"]
        widgets = {
            "client_name": forms.TextInput(attrs={"class": "form-control"}),
            "phone": forms.TextInput(attrs={"class": "form-control"}),
            "email": forms.EmailInput(attrs={"class": "form-control"}),
            "service": forms.Select(attrs={"class": "form-select"}),
            "sqft": forms.NumberInput(attrs={"class": "form-control", "min": 1}),
            "price": forms.NumberInput(attrs={"class": "form-control", "min": 0, "step": "0.01"}),
            "status": forms.Select(attrs={"class": "form-select"}),
        }

    def clean(self):
        cleaned = super().clean()
        service = cleaned.get("service")
        price = cleaned.get("price")

        # Example rule: for REPAIR allow any custom price (including 0)
        # for other services you can still allow 0 if you want
        if service and price is not None and price < 0:
            self.add_error("price", "Price cannot be negative.")

        return cleaned

