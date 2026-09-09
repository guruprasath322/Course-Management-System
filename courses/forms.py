from decimal import Decimal

from django import forms

from .models import Course


class CourseForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            if isinstance(field.widget, forms.CheckboxInput):
                field.widget.attrs.update({'class': 'form-check-input'})
            else:
                field.widget.attrs.update({'class': 'form-control'})

    class Meta:
        model = Course
        fields = [
            'title',
            'description',
            'instructor',
            'duration_weeks',
            'price',
            'category',
            'is_active',
        ]
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
        }

    def clean_title(self):
        title = self.cleaned_data['title'].strip()
        if len(title) < 5:
            raise forms.ValidationError('Title must be at least 5 characters long.')
        return title

    def clean_instructor(self):
        instructor = self.cleaned_data['instructor'].strip()
        if len(instructor) < 3:
            raise forms.ValidationError('Instructor name must be at least 3 characters long.')
        return instructor

    def clean_duration_weeks(self):
        duration_weeks = self.cleaned_data['duration_weeks']
        if duration_weeks <= 0:
            raise forms.ValidationError('Duration must be greater than 0 weeks.')
        if duration_weeks > 520:
            raise forms.ValidationError('Duration seems too large. Please enter a realistic value.')
        return duration_weeks

    def clean_price(self):
        price = self.cleaned_data['price']
        if price < Decimal('0.00'):
            raise forms.ValidationError('Price cannot be negative.')
        return price

    def clean(self):
        cleaned_data = super().clean()
        title = cleaned_data.get('title', '')
        description = cleaned_data.get('description', '')

        if title and description and title.lower() in description.lower() and len(description.strip()) < 20:
            raise forms.ValidationError(
                'Description should provide more detail and not just repeat the title.'
            )
        return cleaned_data
