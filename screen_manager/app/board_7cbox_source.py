"""Fork-specific source routing; other boards retain upstream release handling."""
BOARD = 'waveshare7cbox'
SOURCE = 'https://github.com/mszabo79/homeassistant_espscreen'
REVISION = '3e91ee76b02fb43e92af11fb6578decc4a74ae4c'

def is_box_package(entry):
    return (entry.get('url') in (SOURCE, SOURCE + '.git')
            and entry.get('files') in ([f'packages/{BOARD}.yaml'], f'packages/{BOARD}.yaml'))
