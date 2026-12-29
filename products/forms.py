from django import forms

from core.validators import validate_trimmed_min_length
from .models import PharmaceuticalProduct


class ProductForm(forms.ModelForm):
    """Form for creating and managing pharmaceutical products."""

    class Meta:
        model = PharmaceuticalProduct
        fields = [
            "name",
            "generic_name",
            "sku_code",
            "category",
            "dosage_form",
            "strength",
            "pack_size",
            "description",
            "product_image",
            "is_active",
        ]
        widgets = {
            "description": forms.Textarea(attrs={"rows": 4}),
        }

    def clean_name(self):
        return validate_trimmed_min_length(self.cleaned_data.get("name", ""), 2, "Product name")

    def clean_sku_code(self):
        sku = validate_trimmed_min_length(self.cleaned_data.get("sku_code", ""), 3, "SKU code").upper()
        qs = PharmaceuticalProduct.objects.filter(sku_code=sku)
        if self.instance.pk:
            qs = qs.exclude(pk=self.instance.pk)
        if qs.exists():
            raise forms.ValidationError("A product with this SKU code already exists.")
        return sku
