from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Category
from .forms import CategoryForm


@login_required
def category_list(request):
    categories = Category.objects.select_related('parent').all()
    return render(request, 'categories/category_list.html', {'categories': categories})


@login_required
def category_create(request):
    form = CategoryForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Category created.')
        return redirect('categories:category_list')
    return render(request, 'categories/category_form.html', {'form': form, 'title': 'New Category'})


@login_required
def category_edit(request, pk):
    category = get_object_or_404(Category, pk=pk)
    form = CategoryForm(request.POST or None, instance=category)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Category updated.')
        return redirect('categories:category_list')
    return render(request, 'categories/category_form.html', {'form': form, 'title': 'Edit Category', 'object': category})


@login_required
def category_delete(request, pk):
    category = get_object_or_404(Category, pk=pk)
    if request.method == 'POST':
        category.soft_delete()
        messages.success(request, 'Category removed.')
        return redirect('categories:category_list')
    return render(request, 'categories/category_confirm_delete.html', {'object': category})
