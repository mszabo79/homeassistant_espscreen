"""Fork-specific source routing; other boards retain upstream release handling."""
BOARD = 'waveshare7cbox'
SOURCE = 'https://github.com/mszabo79/homeassistant_espscreen'
REVISION = '9994b4d8a2dd31d894ded90d9ef5bd142824961c'

def is_box_package(entry):
    return (entry.get('url') in (SOURCE, SOURCE + '.git')
            and entry.get('files') in ([f'packages/{BOARD}.yaml'], f'packages/{BOARD}.yaml'))
