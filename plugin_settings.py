from utils import plugins
from utils.install import update_settings

PLUGIN_NAME = 'Coversheet Plugin'
DISPLAY_NAME = 'Coversheet'
DESCRIPTION = 'A plugin to allow authors to upload a cover sheet.'
AUTHOR = 'Andy Byers'
VERSION = '0.1'
SHORT_NAME = 'coversheet'
MANAGER_URL = 'coversheet_manager'
JANEWAY_VERSION = "1.3.8"



class CoversheetPlugin(plugins.Plugin):
    plugin_name = PLUGIN_NAME
    display_name = DISPLAY_NAME
    description = DESCRIPTION
    author = AUTHOR
    short_name = SHORT_NAME
    manager_url = MANAGER_URL

    version = VERSION
    janeway_version = JANEWAY_VERSION
    


def install():
    CoversheetPlugin.install()
    update_settings(
        file_path='plugins/coversheet/install/settings.json'
    )



def hook_registry():
    # On site load, the load function is run for each installed plugin to generate
    # a list of hooks.
    return {
        'submission_files':
            {
                'module': 'plugins.coversheet.hooks',
                'function': 'coversheet_upload',
            },
    }


def register_for_events():
    pass
