from django.shortcuts import render
# Create your views here.

from .models import Countries, Employees, Dependents
from django.http import HttpResponse
from django.db.models import Q


def index_page(request):
    return render(request, "index.html")

def get_max_salary_employees(request,top):
    queryset = Employees.objects.all().order_by('-salary')[:top]
    return render(request, "max_salary.html", {"max_salary": queryset})


def get_dependents(request,employee_id):
    queryset = Dependents.objects.all().filter(employee=employee_id)
    employes = Employees.objects.get(employee_id=employee_id)
    context = {"deps": queryset, "employee": employes}
    return render(request, "dependents.html", context)


# def orm_list(request):
#     queryset = Employees.objects.filter(Q(first_name__startswith="D")|Q(last_name__startswith="H"))
#     print(queryset.query)
#     emp_list = ""
#     for c in queryset:
#         emp_list += f"<li>{c.first_name} {c.last_name}</li>"
#     return HttpResponse(f"<ol>{emp_list}</ol>")