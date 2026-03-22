import os
import shutil

base = r'E:\Systems\Expense-System\templates'

renames = [
    ('pettycash', 'pettycashaccount_list.html', 'account_list.html'),
    ('pettycash', 'pettycashrequest_form.html', 'request_form.html'),
    ('pettycash', 'pettycashrequest_detail.html', 'request_detail.html'),
    ('pettycash', 'pettycashreplenishment_form.html', 'replenish_form.html'),
]

for app, old, new in renames:
    old_p = os.path.join(base, app, old)
    new_p = os.path.join(base, app, new)
    if os.path.exists(old_p):
        shutil.copy(old_p, new_p)

# Create missing confirm delete
confirm_delete = """{% extends 'base.html' %}
{% block title %}Confirm Delete{% endblock %}
{% block content %}
<div class="card border-0 shadow-sm rounded-4 mt-5 mx-auto" style="max-width: 500px;">
    <div class="card-body p-5 text-center">
        <i class="fa-solid fa-triangle-exclamation text-danger fa-4x mb-4"></i>
        <h3 class="fw-bold mb-3">Are you sure?</h3>
        <p class="mb-4">You are about to delete <strong>{{ object }}</strong>. This action cannot be undone.</p>
        <form method="post">
            {% csrf_token %}
            <div class="d-flex justify-content-center gap-3">
                <a href="javascript:history.back()" class="btn btn-outline-secondary px-4">Cancel</a>
                <button type="submit" class="btn btn-danger px-4">Yes, Delete</button>
            </div>
        </form>
    </div>
</div>
{% endblock %}"""

with open(os.path.join(base, 'transactions', 'transaction_confirm_delete.html'), 'w') as f:
    f.write(confirm_delete)

with open(os.path.join(base, 'categories', 'category_confirm_delete.html'), 'w') as f:
    f.write(confirm_delete)
    
# Change password
pw = """{% extends 'base.html' %}
{% load crispy_forms_tags %}
{% block title %}Change Password{% endblock %}
{% block content %}
<div class="card border-0 shadow-sm rounded-4 mt-5 mx-auto" style="max-width: 600px;">
    <div class="card-body p-5">
        <h3 class="fw-bold mb-4">Change Password</h3>
        <form method="post">
            {% csrf_token %}
            {{ form|crispy }}
            <div class="mt-4">
                <button type="submit" class="btn btn-primary">Update Password</button>
            </div>
        </form>
    </div>
</div>
{% endblock %}"""
with open(os.path.join(base, 'users', 'change_password.html'), 'w') as f:
    f.write(pw)

# Pettycash specific
retire = """{% extends 'base.html' %}
{% load crispy_forms_tags %}
{% block title %}Retire Petty Cash{% endblock %}
{% block content %}
<div class="card border-0 shadow-sm rounded-4 mt-5 mx-auto" style="max-width: 600px;">
    <div class="card-body p-5">
        <h3 class="fw-bold mb-4">Retire Petty Cash #{{ request.pk }}</h3>
        <form method="post">
            {% csrf_token %}
            {{ form|crispy }}
            <div class="mt-4 text-end">
                <button type="submit" class="btn btn-success">Submit Retirement</button>
            </div>
        </form>
    </div>
</div>
{% endblock %}"""
with open(os.path.join(base, 'pettycash', 'request_retire.html'), 'w') as f:
    f.write(retire)

with open(os.path.join(base, 'pettycash', 'account_detail.html'), 'w') as f:
    f.write(confirm_delete.replace('Confirm Delete', 'Account Detail').replace('Are you sure?', 'Details')) 

# Reports summary
report_tmpl = """{% extends 'base.html' %}
{% load humanize %}
{% block title %}Summary Report{% endblock %}
{% block content %}
<h2 class="mb-4">Financial Summary</h2>
<div class="card border-0 shadow-sm rounded-4">
    <div class="card-body p-4">
        <h3 class="text-primary">Total: ${{ total|floatformat:2|intcomma }}</h3>
        <ul class="list-group mt-4">
        {% for item in summary %}
            <li class="list-group-item d-flex justify-content-between align-items-center">
                {{ item.category__name }}
                <span class="badge bg-primary rounded-pill">${{ item.total|floatformat:2|intcomma }}</span>
            </li>
        {% endfor %}
        </ul>
    </div>
</div>
{% endblock %}"""

with open(os.path.join(base, 'reports', 'income_summary.html'), 'w') as f:
    f.write(report_tmpl)
with open(os.path.join(base, 'reports', 'expense_summary.html'), 'w') as f:
    f.write(report_tmpl)

print('Custom templates fixed!')
