from django.template import loader

from utils import setting_handler
from submission import forms
from plugins.coversheet.models import Coversheet


def coversheet_upload(context):
    request = context.get('request')
    coversheet_enabled = setting_handler.get_setting(
        setting_group_name='plugin:coversheet',
        setting_name='enable_coversheet_upload',
        journal=request.journal,
    ).processed_value

    if not coversheet_enabled:
        return ''

    coversheet_text = setting_handler.get_setting(
        setting_group_name='plugin:coversheet',
        setting_name='coversheet_text',
        journal=request.journal,
    ).processed_value

    coversheet_form = forms.FileDetails(
        initial={
            "label": 'Cover sheet',
        }
    )

    coversheets = Coversheet.objects.filter(
        article=context.get('article'),
    )

    # Convert RequestContext to plain dict
    context_dict = context.flatten()
    context_dict['coversheet_text'] = coversheet_text
    context_dict['coversheet_form'] = coversheet_form
    context_dict['coversheets'] = coversheets

    template = loader.get_template('coversheet/upload.html')
    return template.render(
        context=context_dict,
        request=request,
    )
