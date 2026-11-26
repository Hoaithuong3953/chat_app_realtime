from rest_framework import serializers

from apps.accounts.enums import Role, Status

class GetAccountsSerializer(serializers.Serializer):
    """Serializer for filtering accounts"""
    q = serializers.CharField(
        required=False,
        allow_blank=True,
    )
    role = serializers.ChoiceField(
        choices=Role.choices,
        required=False,
        allow_null=True,
    )
    status = serializers.ChoiceField(
        choices=Status.choices,
        required=False,
        allow_null=True,
    )
    page = serializers.IntegerField(
        required=False,
        min_value=1,
        default=1,
    )
    page_size = serializers.IntegerField(
        required=False,
        min_value=1,
        max_value=100,
        default=20,
    )

    def validate(self, attrs):
        """Set default values for optional filters"""
        attrs.setdefault("q", None)
        attrs.setdefault("role", None)
        attrs.setdefault("status", None)
        return attrs