from functools import wraps
from fastapi import Depends, HTTPException

from models.user import User
from routers.users import get_current_user


def admin_required(role: str):
    def decorator(func):
        @wraps(func)
        def wrapper(current_user: User = Depends(get_current_user), *args, **kwargs):
            if not current_user.is_admin:
                raise HTTPException(403, "Admin access required")
            return func(*args, **kwargs)
        return wrapper
    return decorator

def staff_required(role: str):
    def decorator(func):
        @wraps(func)
        def wrapper(current_user: User = Depends(get_current_user), *args, **kwargs):
            if not current_user.is_staff:
                raise HTTPException(403, "Staff access required")
            return func(*args, **kwargs)
        return wrapper
    return decorator

