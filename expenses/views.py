from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Sum
from django.contrib.auth.decorators import login_required
from django.db.models.functions import ExtractMonth
from .models import Expense
from .forms import ExpenseForm

@login_required
def home(request):
    print("Logged in user:", request.user)

    user_expenses = Expense.objects.filter(user=request.user)

    total_expense = user_expenses.aggregate(
        total=Sum('amount')
    )['total'] or 0

    food_total = user_expenses.filter(
        category='Food'
    ).aggregate(total=Sum('amount'))['total'] or 0

    travel_total = user_expenses.filter(
        category='Travel'
    ).aggregate(total=Sum('amount'))['total'] or 0

    entertainment_total = user_expenses.filter(
        category='Entertainment'
    ).aggregate(total=Sum('amount'))['total'] or 0

    bill_total = user_expenses.filter(
        category='Bill'
    ).aggregate(total=Sum('amount'))['total'] or 0
    monthly_expenses = (
    user_expenses
    .annotate(month=ExtractMonth('date'))
    .values('month')
    .annotate(total=Sum('amount'))
    .order_by('month')
)
    months = [
    '', 'Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
    'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'
]
    month_labels = []
    month_data = []

    for item in monthly_expenses:
        month_labels.append(months[item['month']])
        month_data.append(float(item['total']))
    
    return render(
        request,
        'expenses/home.html',
        {
            'total_expense': total_expense,
            'food_total': food_total,
            'travel_total': travel_total,
            'entertainment_total': entertainment_total,
            'bill_total': bill_total,
            'food': food_total,
            'travel': travel_total,
            'entertainment': entertainment_total,
            'bill': bill_total,
            'month_labels': month_labels,
            'month_data': month_data,
        }
    )

@login_required
def add_expense(request):

    if request.method == 'POST':

        form = ExpenseForm(request.POST)

        if form.is_valid():

            expense = form.save(commit=False)
            expense.user = request.user
            expense.save()

            return redirect('expense_list')

    else:
        form = ExpenseForm()

    return render(
        request,
        'expenses/add_expense.html',
        {'form': form}
    )
@login_required
def expense_list(request):

    search_query = request.GET.get('search', '')
    category = request.GET.get('category', '')

    expenses = Expense.objects.filter(user=request.user)

    if search_query:
        expenses = expenses.filter(
            title__icontains=search_query
        )

    if category:
        expenses = expenses.filter(
            category=category
        )
    total_expense = expenses.aggregate(
    total=Sum('amount')
    )['total'] or 0

    return render(
        request,
        'expenses/expense_list.html',
        {
            'expenses': expenses,
            'search_query': search_query,
            'selected_category': category,
            'total_expense': total_expense,
        }
    )
@login_required
def edit_expense(request, id):

    expense = get_object_or_404(
        Expense,
        id=id,
        user=request.user
    )

    if request.method == 'POST':

        form = ExpenseForm(
            request.POST,
            instance=expense
        )

        if form.is_valid():
            form.save()
            return redirect('expense_list')

    else:
        form = ExpenseForm(instance=expense)

    return render(
        request,
        'expenses/edit_expense.html',
        {
            'form': form
        }
    )
@login_required
def delete_expense(request, id):

    expense = get_object_or_404(
        Expense,
        id=id,
        user=request.user
    )

    expense.delete()

    return redirect('expense_list')