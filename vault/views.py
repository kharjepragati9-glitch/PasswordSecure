from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib.auth.hashers import make_password, check_password
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.utils import timezone
from django.db import models
from datetime import timedelta
from .models import UserProfile, Password, Note
from .utils import encrypt_data, decrypt_data


def index(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    return render(request, 'index.html')


def register(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        
        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists!')
            return render(request, 'register.html')
        
        if User.objects.filter(email=email).exists():
            messages.error(request, 'Email already registered!')
            return render(request, 'register.html')
        
        user = User.objects.create_user(username=username, email=email, password=password)
        UserProfile.objects.create(user=user)
        messages.success(request, 'Registration successful! Please log in.')
        return redirect('login')
    
    return render(request, 'register.html')


def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            auth_login(request, user)
            messages.success(request, f'Welcome back, {user.username}!')
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid username or password!')
    
    return render(request, 'login.html')


def logout_view(request):
    auth_logout(request)
    messages.info(request, 'You have been logged out successfully.')
    return redirect('index')


@login_required
def dashboard(request):
    password_count = Password.objects.filter(user=request.user).count()
    note_count = Note.objects.filter(user=request.user).count()
    
    profile, _ = UserProfile.objects.get_or_create(user=request.user)
    master_password_set = profile.master_password_hash is not None
    
    return render(request, 'dashboard.html', {
        'password_count': password_count,
        'note_count': note_count,
        'master_password_set': master_password_set
    })


@login_required
def passwords(request):
    profile, _ = UserProfile.objects.get_or_create(user=request.user)
    
    if not profile.master_password_hash:
        messages.warning(request, 'You need to set up a master password before accessing your passwords.')
        return redirect('setup_master_password')
    
    passwords = Password.objects.filter(user=request.user)
    auth_required = request.GET.get('auth_required')
    
    return render(request, 'passwords.html', {
        'passwords': passwords,
        'auth_required': auth_required
    })


@login_required
def add_password(request):
    if request.method == 'POST':
        website = request.POST.get('website')
        username = request.POST.get('username')
        password = request.POST.get('password')
        notes = request.POST.get('notes', '')
        
        # Calculate strength
        from .utils import calculate_password_strength, check_password_breach
        strength_score, _, _ = calculate_password_strength(password)
        
        # Check for breaches
        is_breached, _ = check_password_breach(password)
        
        encrypted_password = encrypt_data(password)
        
        Password.objects.create(
            website=website,
            username=username,
            encrypted_password=encrypted_password,
            user=request.user,
            strength_score=strength_score,
            is_breached=is_breached,
            breach_checked_at=timezone.now(),
            notes=notes
        )
        
        if is_breached:
            messages.warning(request, 'Password saved, but it has been found in data breaches! Consider changing it.')
        else:
            messages.success(request, 'Password saved successfully!')
        
        return redirect('passwords')
    
    return render(request, 'add_password.html')


@login_required
def setup_master_password(request):
    profile, _ = UserProfile.objects.get_or_create(user=request.user)
    
    if request.method == 'POST':
        current_password = request.POST.get('current_password')
        master_password = request.POST.get('master_password')
        confirm_password = request.POST.get('confirm_password')
        
        if not request.user.check_password(current_password):
            messages.error(request, 'Invalid current password!')
            return render(request, 'setup_master_password.html', {'user': request.user})
        
        if master_password != confirm_password:
            messages.error(request, 'Master passwords do not match!')
            return render(request, 'setup_master_password.html', {'user': request.user})
        
        if len(master_password) < 8:
            messages.error(request, 'Master password must be at least 8 characters long!')
            return render(request, 'setup_master_password.html', {'user': request.user})
        
        profile.master_password_hash = make_password(master_password)
        profile.save()
        
        messages.success(request, 'Master password set successfully! You can now access your encrypted data.')
        return redirect('dashboard')
    
    return render(request, 'setup_master_password.html', {'user': request.user})


@login_required
def change_master_password(request):
    profile, _ = UserProfile.objects.get_or_create(user=request.user)
    
    if not profile.master_password_hash:
        messages.warning(request, 'You need to set up a master password first.')
        return redirect('setup_master_password')
    
    if request.method == 'POST':
        current_password = request.POST.get('current_password')
        current_master = request.POST.get('current_master')
        new_master = request.POST.get('new_master')
        confirm_master = request.POST.get('confirm_master')
        
        if not request.user.check_password(current_password):
            messages.error(request, 'Invalid current account password!')
            return render(request, 'change_master_password.html', {'user': request.user})
        
        if not check_password(current_master, profile.master_password_hash):
            messages.error(request, 'Invalid current master password!')
            return render(request, 'change_master_password.html', {'user': request.user})
        
        if new_master != confirm_master:
            messages.error(request, 'New master passwords do not match!')
            return render(request, 'change_master_password.html', {'user': request.user})
        
        if len(new_master) < 8:
            messages.error(request, 'New master password must be at least 8 characters long!')
            return render(request, 'change_master_password.html', {'user': request.user})
        
        profile.master_password_hash = make_password(new_master)
        profile.save()
        
        request.session.pop('master_verified', None)
        request.session.pop('master_verified_time', None)
        
        messages.success(request, 'Master password changed successfully!')
        return redirect('dashboard')
    
    return render(request, 'change_master_password.html', {'user': request.user})


@login_required
@require_POST
def clear_master_verification(request):
    request.session.pop('master_verified', None)
    request.session.pop('master_verified_time', None)
    return JsonResponse({'success': True})


@login_required
@require_POST
def verify_master_password(request):
    import json
    data = json.loads(request.body)
    master_password = data.get('master_password')
    
    profile, _ = UserProfile.objects.get_or_create(user=request.user)
    
    if not profile.master_password_hash:
        return JsonResponse({'success': False, 'error': 'Master password not set', 'setup_required': True}, status=400)
    
    if check_password(master_password, profile.master_password_hash):
        request.session['master_verified'] = True
        request.session['master_verified_time'] = timezone.now().isoformat()
        return JsonResponse({'success': True})
    else:
        return JsonResponse({'success': False, 'error': 'Invalid master password'}, status=401)


@login_required
def view_password(request, password_id):
    if not request.session.get('master_verified'):
        return JsonResponse({'error': 'Master password required', 'require_auth': True}, status=401)
    
    if 'master_verified_time' in request.session:
        verified_time = timezone.datetime.fromisoformat(request.session['master_verified_time'])
        if timezone.now() - verified_time > timedelta(minutes=5):
            request.session.pop('master_verified', None)
            request.session.pop('master_verified_time', None)
            return JsonResponse({'error': 'Master password expired', 'require_auth': True}, status=401)
    
    password = get_object_or_404(Password, id=password_id, user=request.user)
    decrypted_password = decrypt_data(password.encrypted_password)
    return JsonResponse({'password': decrypted_password})


@login_required
def delete_password(request, password_id):
    password = get_object_or_404(Password, id=password_id, user=request.user)
    password.delete()
    messages.success(request, 'Password deleted successfully!')
    return redirect('passwords')


@login_required
def notes(request):
    profile, _ = UserProfile.objects.get_or_create(user=request.user)
    
    if not profile.master_password_hash:
        messages.warning(request, 'You need to set up a master password before accessing your notes.')
        return redirect('setup_master_password')
    
    notes = Note.objects.filter(user=request.user)
    auth_required = request.GET.get('auth_required')
    action = request.GET.get('action', 'view')
    
    return render(request, 'notes.html', {
        'notes': notes,
        'auth_required': auth_required,
        'action': action
    })


@login_required
def add_note(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        content = request.POST.get('content')
        category = request.POST.get('category')
        
        encrypted_content = encrypt_data(content)
        
        Note.objects.create(
            title=title,
            encrypted_content=encrypted_content,
            category=category,
            user=request.user
        )
        
        messages.success(request, 'Note saved successfully!')
        return redirect('notes')
    
    return render(request, 'add_note.html')


@login_required
def view_note(request, note_id):
    if not request.session.get('master_verified'):
        return redirect('notes', auth_required=note_id)
    
    if 'master_verified_time' in request.session:
        verified_time = timezone.datetime.fromisoformat(request.session['master_verified_time'])
        if timezone.now() - verified_time > timedelta(minutes=5):
            request.session.pop('master_verified', None)
            request.session.pop('master_verified_time', None)
            return redirect('notes', auth_required=note_id)
    
    note = get_object_or_404(Note, id=note_id, user=request.user)
    decrypted_content = decrypt_data(note.encrypted_content)
    return render(request, 'view_note.html', {'note': note, 'content': decrypted_content})


@login_required
def edit_note(request, note_id):
    note = get_object_or_404(Note, id=note_id, user=request.user)
    
    if request.method == 'POST':
        note.title = request.POST.get('title')
        content = request.POST.get('content')
        note.encrypted_content = encrypt_data(content)
        note.category = request.POST.get('category')
        note.save()
        
        messages.success(request, 'Note updated successfully!')
        return redirect('notes')
    
    if not request.session.get('master_verified'):
        return redirect('notes', auth_required=note_id, action='edit')
    
    if 'master_verified_time' in request.session:
        verified_time = timezone.datetime.fromisoformat(request.session['master_verified_time'])
        if timezone.now() - verified_time > timedelta(minutes=5):
            request.session.pop('master_verified', None)
            request.session.pop('master_verified_time', None)
            return redirect('notes', auth_required=note_id, action='edit')
    
    decrypted_content = decrypt_data(note.encrypted_content)
    return render(request, 'edit_note.html', {'note': note, 'content': decrypted_content})


@login_required
def delete_note(request, note_id):
    note = get_object_or_404(Note, id=note_id, user=request.user)
    note.delete()
    messages.success(request, 'Note deleted successfully!')
    return redirect('notes')


# ============================================
# NEW FEATURES: Password Generator, Breach Detection, Security Dashboard, Export
# ============================================

import json
import csv
from django.http import HttpResponse
from .utils import (
    calculate_password_strength, 
    generate_password, 
    check_password_breach,
    get_password_age_days
)
from .models import PasswordHistory


@login_required
def generate_password_api(request):
    """API endpoint for password generation"""
    if request.method == 'POST':
        data = json.loads(request.body)
        length = int(data.get('length', 16))
        use_upper = data.get('use_upper', True)
        use_lower = data.get('use_lower', True)
        use_digits = data.get('use_digits', True)
        use_special = data.get('use_special', True)
        exclude_ambiguous = data.get('exclude_ambiguous', False)
        
        password = generate_password(
            length=length,
            use_upper=use_upper,
            use_lower=use_lower,
            use_digits=use_digits,
            use_special=use_special,
            exclude_ambiguous=exclude_ambiguous
        )
        
        score, strength, suggestions = calculate_password_strength(password)
        
        return JsonResponse({
            'password': password,
            'strength_score': score,
            'strength_label': strength,
            'suggestions': suggestions
        })
    
    return JsonResponse({'error': 'Invalid request'}, status=400)


@login_required
def check_strength_api(request):
    """API endpoint for password strength checking"""
    if request.method == 'POST':
        data = json.loads(request.body)
        password = data.get('password', '')
        
        score, strength, suggestions = calculate_password_strength(password)
        
        return JsonResponse({
            'strength_score': score,
            'strength_label': strength,
            'suggestions': suggestions
        })
    
    return JsonResponse({'error': 'Invalid request'}, status=400)


@login_required
def check_breach_api(request):
    """API endpoint for breach checking"""
    if request.method == 'POST':
        data = json.loads(request.body)
        password = data.get('password', '')
        
        is_breached, count = check_password_breach(password)
        
        return JsonResponse({
            'is_breached': is_breached,
            'breach_count': count
        })
    
    return JsonResponse({'error': 'Invalid request'}, status=400)


@login_required
def security_dashboard(request):
    """Security analytics dashboard"""
    passwords = Password.objects.filter(user=request.user)
    
    # Calculate statistics
    total_passwords = passwords.count()
    weak_passwords = passwords.filter(strength_score__lt=40).count()
    medium_passwords = passwords.filter(strength_score__gte=40, strength_score__lt=60).count()
    strong_passwords = passwords.filter(strength_score__gte=60, strength_score__lt=80).count()
    very_strong_passwords = passwords.filter(strength_score__gte=80).count()
    
    breached_passwords = passwords.filter(is_breached=True).count()
    favorite_passwords = passwords.filter(is_favorite=True).count()
    
    # Password age analysis
    old_passwords = 0  # > 90 days
    aging_passwords = 0  # 30-90 days
    fresh_passwords = 0  # < 30 days
    
    for pwd in passwords:
        age = get_password_age_days(pwd.created_at)
        if age > 90:
            old_passwords += 1
        elif age > 30:
            aging_passwords += 1
        else:
            fresh_passwords += 1
    
    # Average strength
    avg_strength = passwords.aggregate(models.Avg('strength_score'))['strength_score__avg'] or 0
    
    # Security score (0-100)
    security_score = 100
    if total_passwords > 0:
        security_score -= (weak_passwords / total_passwords) * 30
        security_score -= (breached_passwords / total_passwords) * 40
        security_score -= (old_passwords / total_passwords) * 20
        security_score = max(0, int(security_score))
    
    context = {
        'total_passwords': total_passwords,
        'weak_passwords': weak_passwords,
        'medium_passwords': medium_passwords,
        'strong_passwords': strong_passwords,
        'very_strong_passwords': very_strong_passwords,
        'breached_passwords': breached_passwords,
        'favorite_passwords': favorite_passwords,
        'old_passwords': old_passwords,
        'aging_passwords': aging_passwords,
        'fresh_passwords': fresh_passwords,
        'avg_strength': round(avg_strength, 1),
        'security_score': security_score,
        'passwords': passwords[:10]  # Recent passwords for display
    }
    
    return render(request, 'security_dashboard.html', context)


@login_required
def export_passwords_csv(request):
    """Export passwords to CSV (encrypted passwords are not exported for security)"""
    passwords = Password.objects.filter(user=request.user)
    
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="secure_vault_passwords.csv"'
    
    writer = csv.writer(response)
    writer.writerow(['Website', 'Username', 'Notes', 'Created', 'Updated', 'Strength Score', 'Is Breached', 'Is Favorite'])
    
    for pwd in passwords:
        writer.writerow([
            pwd.website,
            pwd.username,
            pwd.notes or '',
            pwd.created_at.strftime('%Y-%m-%d %H:%M:%S'),
            pwd.updated_at.strftime('%Y-%m-%d %H:%M:%S'),
            pwd.strength_score,
            'Yes' if pwd.is_breached else 'No',
            'Yes' if pwd.is_favorite else 'No'
        ])
    
    return response


@login_required
def export_notes_csv(request):
    """Export notes to CSV (encrypted content is not exported for security)"""
    notes = Note.objects.filter(user=request.user)
    
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="secure_vault_notes.csv"'
    
    writer = csv.writer(response)
    writer.writerow(['Title', 'Category', 'Created', 'Updated'])
    
    for note in notes:
        writer.writerow([
            note.title,
            note.category,
            note.created_at.strftime('%Y-%m-%d %H:%M:%S'),
            note.updated_at.strftime('%Y-%m-%d %H:%M:%S')
        ])
    
    return response


@login_required
def password_history_view(request, password_id):
    """View password change history"""
    password = get_object_or_404(Password, id=password_id, user=request.user)
    history = PasswordHistory.objects.filter(password=password)[:5]  # Last 5 changes
    
    return render(request, 'password_history.html', {
        'password': password,
        'history': history
    })


@login_required
def toggle_favorite(request, password_id):
    """Toggle password favorite status"""
    if request.method == 'POST':
        password = get_object_or_404(Password, id=password_id, user=request.user)
        password.is_favorite = not password.is_favorite
        password.save()
        
        return JsonResponse({
            'success': True,
            'is_favorite': password.is_favorite
        })
    
    return JsonResponse({'error': 'Invalid request'}, status=400)


@login_required
def bulk_breach_check(request):
    """Check all passwords for breaches"""
    if request.method == 'POST':
        passwords = Password.objects.filter(user=request.user)
        checked = 0
        breached = 0
        
        for pwd in passwords:
            decrypted = decrypt_data(pwd.encrypted_password)
            is_breached, count = check_password_breach(decrypted)
            
            pwd.is_breached = is_breached
            pwd.breach_checked_at = timezone.now()
            pwd.save()
            
            checked += 1
            if is_breached:
                breached += 1
        
        messages.success(request, f'Checked {checked} passwords. Found {breached} breached passwords.')
        return redirect('security_dashboard')
    
    return redirect('security_dashboard')
