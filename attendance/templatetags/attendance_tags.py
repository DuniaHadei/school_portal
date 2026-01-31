from django import template

register = template.Library()

@register.filter
def get_item_status(dictionary, key):
    item = dictionary.get(key)
    return item[0] if item else None

@register.filter
def get_item_remarks(dictionary, key):
    item = dictionary.get(key)
    return item[1] if item else ""

@register.filter
def has_student(dictionary, key):
    return key in dictionary

@register.filter
def get_item(dictionary, key):
    return dictionary.get(key)
