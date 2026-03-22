from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Company, Branch, Department, Project
from .forms import CompanyForm, BranchForm, DepartmentForm, ProjectForm


@login_required
def company_list(request):
    companies = Company.objects.all()
    return render(request, 'companies/company_list.html', {'companies': companies})


@login_required
def company_create(request):
    form = CompanyForm(request.POST or None, request.FILES or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Company created.')
        return redirect('companies:company_list')
    return render(request, 'companies/company_form.html', {'form': form, 'title': 'Add Company'})


@login_required
def company_edit(request, pk):
    company = get_object_or_404(Company, pk=pk)
    form = CompanyForm(request.POST or None, request.FILES or None, instance=company)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Company updated.')
        return redirect('companies:company_list')
    return render(request, 'companies/company_form.html', {'form': form, 'title': 'Edit Company', 'object': company})


@login_required
def branch_list(request):
    branches = Branch.objects.select_related('company').all()
    return render(request, 'companies/branch_list.html', {'branches': branches})


@login_required
def branch_create(request):
    form = BranchForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Branch created.')
        return redirect('companies:branch_list')
    return render(request, 'companies/branch_form.html', {'form': form, 'title': 'Add Branch'})


@login_required
def branch_edit(request, pk):
    branch = get_object_or_404(Branch, pk=pk)
    form = BranchForm(request.POST or None, instance=branch)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Branch updated.')
        return redirect('companies:branch_list')
    return render(request, 'companies/branch_form.html', {'form': form, 'title': 'Edit Branch', 'object': branch})


@login_required
def department_list(request):
    departments = Department.objects.select_related('company', 'branch').all()
    return render(request, 'companies/department_list.html', {'departments': departments})


@login_required
def department_create(request):
    form = DepartmentForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Department created.')
        return redirect('companies:department_list')
    return render(request, 'companies/department_form.html', {'form': form, 'title': 'Add Department'})


@login_required
def project_list(request):
    projects = Project.objects.select_related('company', 'branch', 'department').all()
    return render(request, 'companies/project_list.html', {'projects': projects})


@login_required
def project_create(request):
    form = ProjectForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Project created.')
        return redirect('companies:project_list')
    return render(request, 'companies/project_form.html', {'form': form, 'title': 'Add Project'})
