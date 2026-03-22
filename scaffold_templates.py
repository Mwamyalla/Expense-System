import os

BASE_DIR = r"E:\Systems\Expense-System\templates"

apps = {
    'companies': {
        'company': ['list', 'form'],
        'branch': ['list', 'form'],
        'department': ['list', 'form'],
        'project': ['list', 'form'],
    },
    'accounts': {
        'account': ['list', 'form', 'detail', 'transfer'],
    },
    'categories': {
        'category': ['list', 'form'],
    },
    'transactions': {
        'transaction': ['list', 'form', 'detail', 'voucher', 'attachment_form'],
    },
    'income': {
        'income': ['list', 'form'],
    },
    'expenses': {
        'expense': ['list', 'form'],
    },
    'budgets': {
        'budget': ['list', 'form', 'detail'],
        'budgetline': ['form'],
    },
    'approvals': {
        'approval': ['list', 'detail', 'form'],
        'approvalstep': ['form'],
    },
    'receivables': {
        'receivable': ['list', 'form', 'detail'],
        'receivablepayment': ['form'],
    },
    'payables': {
        'payable': ['list', 'form', 'detail'],
        'payablepayment': ['form'],
    },
    'pettycash': {
        'pettycashaccount': ['list', 'form'],
        'pettycashrequest': ['list', 'form', 'detail'],
        'pettycashreplenishment': ['form'],
    },
    'reports': {
        'report': ['dashboard', 'cashflow', 'statements'],
    },
    'notifications': {
        'notification': ['list'],
    },
    'audits': {
        'auditlog': ['list'],
    }
}

list_template = """{%% extends 'base.html' %%}
{%% block title %%}%s List{%% endblock %%}
{%% block content %%}
<div class="d-flex justify-content-between align-items-center mb-4 fade-in">
    <div>
        <h2 class="h3 mb-1">%s Directory</h2>
        <p class="text-muted mb-0">Manage your %ss.</p>
    </div>
    <div>
        <a href="{%% url '%s:%s_create' %%}" class="btn btn-primary rounded-3">
            <i class="fa-solid fa-plus me-1"></i> Add New
        </a>
    </div>
</div>

<div class="card border-0 shadow-sm rounded-4 fade-in" style="animation-delay: 0.1s;">
    <div class="card-body p-0">
        <div class="table-responsive">
            <table class="table table-hover align-middle mb-0">
                <thead class="table-light text-muted">
                    <tr>
                        <th class="ps-4 border-0">Item</th>
                        <th class="border-0 text-end pe-4">Actions</th>
                    </tr>
                </thead>
                <tbody>
                    {%% for obj in object_list %%}
                    <tr>
                        <td class="ps-4 fw-medium">{{ obj.name|default:obj }}</td>
                        <td class="text-end pe-4">
                            <a href="{%% if hasattr(obj, 'get_absolute_url') %%}{{ obj.get_absolute_url }}{%% else %%}#{%% endif %%}" class="btn btn-sm btn-light text-primary rounded-3 me-2" data-bs-toggle="tooltip" title="View"><i class="fa-solid fa-eye"></i></a>
                            <a class="btn btn-sm btn-light text-warning rounded-3" href="?edit={{ obj.pk }}"><i class="fa-solid fa-pen"></i></a>
                        </td>
                    </tr>
                    {%% empty %%}
                    <tr>
                        <td colspan="2" class="text-center py-5 text-muted">
                            <i class="fa-solid fa-folder-open fa-3x opacity-25 mb-3"></i>
                            <p class="mb-0">No records found.</p>
                        </td>
                    </tr>
                    {%% endfor %%}
                </tbody>
            </table>
        </div>
    </div>
</div>
{%% endblock %%}
"""

form_template = """{%% extends 'base.html' %%}
{%% load crispy_forms_tags %%}

{%% block title %%}{%% if object %%}Edit %s{%% else %%}Add %s{%% endif %%}{%% endblock %%}

{%% block content %%}
<div class="d-flex justify-content-between align-items-center mb-4 fade-in">
    <div>
        <h2 class="h3 mb-1">{%% if object %%}Edit %s{%% else %%}Add %s{%% endif %%}</h2>
        <p class="text-muted mb-0">Fill in the form details below.</p>
    </div>
    <div>
        <a href="javascript:history.back()" class="btn btn-outline-secondary rounded-3">
            <i class="fa-solid fa-arrow-left me-1"></i> Back
        </a>
    </div>
</div>

<div class="row fade-in" style="animation-delay: 0.1s;">
    <div class="col-md-10 col-lg-8">
        <div class="card border-0 shadow-sm rounded-4">
            <div class="card-body p-4 p-md-5">
                <form method="post" enctype="multipart/form-data">
                    {%% csrf_token %%}
                    {{ form|crispy }}
                    <div class="mt-4 text-end">
                        <button type="submit" class="btn btn-primary rounded-3 px-4">Save</button>
                    </div>
                </form>
            </div>
        </div>
    </div>
</div>
{%% endblock %%}
"""

detail_template = """{%% extends 'base.html' %%}

{%% block title %%}%s Details{%% endblock %%}

{%% block content %%}
<div class="d-flex justify-content-between align-items-center mb-4 fade-in">
    <div>
        <h2 class="h3 mb-1">{{ object }}</h2>
        <p class="text-muted mb-0">%s detail view.</p>
    </div>
    <div>
        <a href="javascript:history.back()" class="btn btn-outline-secondary rounded-3">
            <i class="fa-solid fa-arrow-left me-1"></i> Back
        </a>
    </div>
</div>

<div class="row fade-in" style="animation-delay: 0.1s;">
    <div class="col-md-12">
        <div class="card border-0 shadow-sm rounded-4">
            <div class="card-body p-4">
                <h5 class="fw-bold">Details</h5>
                <hr>
                <div class="row mb-3">
                    <div class="col-md-3 text-muted fw-bold small text-uppercase">Summary</div>
                    <div class="col-md-9">{{ object }}</div>
                </div>
            </div>
        </div>
    </div>
</div>
{%% endblock %%}
"""

for app, definitions in apps.items():
    app_dir = os.path.join(BASE_DIR, app)
    os.makedirs(app_dir, exist_ok=True)
    
    for model, views in definitions.items():
        title = model.replace('_', ' ').title()
        
        if 'list' in views:
            file_name = f"{model}_list.html"
            content = list_template % (title, title, title, app, model)
            with open(os.path.join(app_dir, file_name), 'w') as f:
                f.write(content)
        
        if 'form' in views:
            file_name = f"{model}_form.html"
            content = form_template % (title, title, title, title)
            with open(os.path.join(app_dir, file_name), 'w') as f:
                f.write(content)
                
        if 'detail' in views:
            file_name = f"{model}_detail.html"
            content = detail_template % (title, title)
            with open(os.path.join(app_dir, file_name), 'w') as f:
                f.write(content)

print("Template scaffolding complete!")
