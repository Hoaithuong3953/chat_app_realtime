from rest_framework import serializers

from apps.accounts.enums import Status

class UpdateAccountSerializer(serializers.Serializer):
    """Serializer for updating account status"""
    status = serializers.ChoiceField(
        choices=Status.choices,
        required=True
    )