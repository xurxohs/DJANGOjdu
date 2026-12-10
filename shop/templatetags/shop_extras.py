from decimal import Decimal, InvalidOperation
from django import template

register = template.Library()


@register.filter
def uzs(value):
    """Format numeric price with space thousand separators (e.g. 12 500 000)."""
    if value is None or value == '':
        return '0'
    try:
        dec = Decimal(str(value))
    except (InvalidOperation, ValueError):
        return value
    if dec == dec.to_integral_value():
        return f"{int(dec):,}".replace(",", " ")
    formatted = f"{dec:,.2f}".replace(",", " ")
    return formatted.rstrip("0").rstrip(".")
