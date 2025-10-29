from django import forms
from .models import Student, Class

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = [
            'roll_number',
            'name',
            'email',
            'gender',
            'dob',
            'contact_no',
            'course',
            'student_class',  # <-- include the Class foreign key
            'admission_date',
            'state',
            'city',
            'pin_code',
            'address',
        ]
        widgets = {
            'dob': forms.DateInput(attrs={'type': 'date'}),
            'admission_date': forms.DateInput(attrs={'type': 'date'}),
        }
    
    # Optional: make class field a dropdown with readable labels
    student_class = forms.ModelChoiceField(
        queryset=Class.objects.all(),
        empty_label="Select Class"
    )
