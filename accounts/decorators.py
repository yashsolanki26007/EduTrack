from functools import wraps
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden


def role_required(*allowed_roles):
    def decorator(view_func):
        @login_required
        @wraps(view_func)
        def wrapper(request, *args, **kwargs):

            # Superusers always have full access
            if request.user.is_superuser:
                return view_func(request, *args, **kwargs)

            # Check whether the user has a profile
            if not hasattr(request.user, 'profile'):
                return HttpResponseForbidden('User profile not found.')

            user_role = request.user.profile.role

            # Check the user's permission
            if user_role in allowed_roles:
                return view_func(request, *args, **kwargs)

            return HttpResponseForbidden(
                'Access denied. You do not have permission to view this page.'
            )

        return wrapper
    return decorator
