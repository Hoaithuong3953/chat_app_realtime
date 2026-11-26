"""
Enumrations used by the auth module
"""
from django.db import models

class Role(models.TextChoices):
    """Available roles for accounts"""
    ADMIN = "ADMIN", "admin"
    USER = "USER", "user"

class Status(models.TextChoices):
    """Availabel status for accounts"""
    NOT_VERIFIED = "NOT_VERIFIED", "not_verified"
    ACTIVE = "ACTIVE", "active"
    INACTIVE = "INACTIVE", "inactive"