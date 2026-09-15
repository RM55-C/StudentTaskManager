from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone

from .models import Task


def register(request):

    if request.method == 'POST':

        form = UserCreationForm(request.POST)

        if form.is_valid():

            user = form.save()

            login(request, user)

            messages.success(
                request,
                'Account created successfully!'
            )

            return redirect('dashboard')

    else:

        form = UserCreationForm()

    return render(
        request,
        'tasks/register.html',
        {
            'form': form
        }
    )


@login_required
def dashboard(request):

    all_tasks = Task.objects.filter(
        user=request.user
    )

    search = request.GET.get(
        'search',
        ''
    ).strip()

    status = request.GET.get(
        'status',
        ''
    )

    priority = request.GET.get(
        'priority',
        ''
    )

    tasks = all_tasks

    if search:

        tasks = tasks.filter(
            title__icontains=search
        )

    if status == 'completed':

        tasks = tasks.filter(
            completed=True
        )

    elif status == 'pending':

        tasks = tasks.filter(
            completed=False
        )

    if priority in ['low', 'medium', 'high']:

        tasks = tasks.filter(
            priority=priority
        )

    tasks = tasks.order_by(
        'completed',
        'due_date',
        '-created_at'
    )

    today = timezone.localdate()

    # Add overdue information to each task
    for task in tasks:

        task.is_overdue = (
            task.due_date is not None
            and task.due_date < today
            and not task.completed
        )

    total_tasks = all_tasks.count()

    completed_tasks = all_tasks.filter(
        completed=True
    ).count()

    pending_tasks = all_tasks.filter(
        completed=False
    ).count()

    overdue_tasks = all_tasks.filter(
        completed=False,
        due_date__lt=today
    ).count()

    if total_tasks > 0:

        completion_percentage = round(
            (completed_tasks / total_tasks) * 100
        )

    else:

        completion_percentage = 0

    return render(
        request,
        'tasks/dashboard.html',
        {
            'tasks': tasks,
            'total_tasks': total_tasks,
            'completed_tasks': completed_tasks,
            'pending_tasks': pending_tasks,
            'overdue_tasks': overdue_tasks,
            'completion_percentage': completion_percentage,
            'search': search,
            'selected_status': status,
            'selected_priority': priority,
        }
    )


@login_required
def add_task(request):

    if request.method == 'POST':

        title = request.POST.get(
            'title',
            ''
        ).strip()

        description = request.POST.get(
            'description',
            ''
        ).strip()

        priority = request.POST.get(
            'priority',
            'medium'
        )

        due_date = request.POST.get(
            'due_date',
            ''
        )

        if not title:

            messages.error(
                request,
                'Task title cannot be empty.'
            )

            return render(
                request,
                'tasks/add_task.html'
            )

        if priority not in [
            'low',
            'medium',
            'high'
        ]:

            priority = 'medium'

        Task.objects.create(
            user=request.user,
            title=title,
            description=description,
            priority=priority,
            due_date=due_date or None
        )

        messages.success(
            request,
            'Task added successfully!'
        )

        return redirect('dashboard')

    return render(
        request,
        'tasks/add_task.html'
    )


@login_required
def complete_task(request, task_id):

    task = Task.objects.get(
        id=task_id,
        user=request.user
    )

    task.completed = True

    task.save()

    messages.success(
        request,
        'Task marked as completed!'
    )

    return redirect('dashboard')


@login_required
def delete_task(request, task_id):

    task = Task.objects.get(
        id=task_id,
        user=request.user
    )

    task.delete()

    messages.success(
        request,
        'Task deleted successfully!'
    )

    return redirect('dashboard')


@login_required
def edit_task(request, task_id):

    task = Task.objects.get(
        id=task_id,
        user=request.user
    )

    if request.method == 'POST':

        title = request.POST.get(
            'title',
            ''
        ).strip()

        description = request.POST.get(
            'description',
            ''
        ).strip()

        priority = request.POST.get(
            'priority',
            'medium'
        )

        due_date = request.POST.get(
            'due_date',
            ''
        )

        if not title:

            messages.error(
                request,
                'Task title cannot be empty.'
            )

            return render(
                request,
                'tasks/edit_task.html',
                {
                    'task': task
                }
            )

        if priority not in [
            'low',
            'medium',
            'high'
        ]:

            priority = 'medium'

        task.title = title

        task.description = description

        task.priority = priority

        task.due_date = due_date or None

        task.save()

        messages.success(
            request,
            'Task updated successfully!'
        )

        return redirect('dashboard')

    return render(
        request,
        'tasks/edit_task.html',
        {
            'task': task
        }
    )


@login_required
def profile(request):

    return render(
        request,
        'tasks/profile.html'
    )