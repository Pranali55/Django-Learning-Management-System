from django import template
register = template.Library()

@register.filter
def get_item(mapping, key):
    item = mapping.get(key, {}) if mapping else {}
    return item.get("percent", 0)

@register.filter
def get_done(mapping, key):
    item = mapping.get(key, {}) if mapping else {}
    return item.get("done", 0)

@register.filter
def get_total(mapping, key):
    item = mapping.get(key, {}) if mapping else {}
    return item.get("total", 0)
