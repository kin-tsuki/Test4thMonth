from django import forms
from tasks.models import Task, Category



class SearchForm(forms.Form):
    search = forms.CharField(max_length=100, required=False)
    category_id = forms.ModelChoiceField(queryset=Category.objects.all(), required=False)
   
class CreateTaskForm(forms.Form):
    title = forms.CharField(max_length=255, required=False)
    description = forms.CharField(max_length=1000, required=False)
    category = forms.CharField(max_length=255, required=False)  

    
    def clean(self):
        cleaned_data = super().clean()
        title = cleaned_data.get("title")
        description = cleaned_data.get("description")
        category = cleaned_data.get("category")

        if not title:
            raise forms.ValidationError("Title is required")
        return cleaned_data
            

        

