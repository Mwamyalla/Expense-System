from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Budget, BudgetLine
from .forms import BudgetForm, BudgetLineForm


@login_required
def budget_list(request):
    budgets = Budget.objects.prefetch_related('lines').filter(is_deleted=False)
    if request.user.is_personal:
        budgets = budgets.filter(owner=request.user)
    return render(request, 'budgets/budget_list.html', {'budgets': budgets})


@login_required
def budget_create(request):
    form = BudgetForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        budget = form.save(commit=False)
        budget.created_by = request.user
        if request.user.is_personal:
            budget.owner = request.user
        budget.save()
        messages.success(request, f'Budget "{budget.name}" created.')
        return redirect('budgets:budget_detail', pk=budget.pk)
    return render(request, 'budgets/budget_form.html', {'form': form, 'title': 'New Budget'})


@login_required
def budget_detail(request, pk):
    budget = get_object_or_404(Budget, pk=pk)
    lines = budget.lines.select_related('category').all()
    line_form = BudgetLineForm(request.POST or None)
    if request.method == 'POST' and line_form.is_valid():
        line = line_form.save(commit=False)
        line.budget = budget
        line.save()
        line.refresh_spent()
        messages.success(request, 'Budget line added.')
        return redirect('budgets:budget_detail', pk=pk)
    return render(request, 'budgets/budget_detail.html', {
        'budget': budget, 'lines': lines, 'line_form': line_form
    })


@login_required
def budget_edit(request, pk):
    budget = get_object_or_404(Budget, pk=pk)
    form = BudgetForm(request.POST or None, instance=budget)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Budget updated.')
        return redirect('budgets:budget_detail', pk=pk)
    return render(request, 'budgets/budget_form.html', {'form': form, 'title': 'Edit Budget', 'object': budget})


@login_required
def budget_activate(request, pk):
    budget = get_object_or_404(Budget, pk=pk)
    if request.method == 'POST':
        budget.status = Budget.STATUS_ACTIVE
        budget.save()
        messages.success(request, f'Budget "{budget.name}" activated.')
    return redirect('budgets:budget_detail', pk=pk)
