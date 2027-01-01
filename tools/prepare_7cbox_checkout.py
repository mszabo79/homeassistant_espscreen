#!/usr/bin/env python3
"""Create a local-only 7C-BOX checkout without changing shared board packages."""
import argparse
import shutil
import re
import json
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AFE = Path('packages/hardware/parts/7c-box-afe.yaml')
REMOTE = '''      type: git
      url: https://github.com/mszabo79/homeassistant_espscreen.git
      ref: ${GITHUB_REF}
      path: vendor/audio-stack/components
    refresh: 0s
'''
LOCAL = '''      type: local
      path: ../vendor/audio-stack/components
'''

TRANSLATIONS = Path('screen_manager/translations')

def verify_translations(root):
    """Use the unchanged upstream generator with its real checkout-relative paths."""
    root = Path(root)
    component = root / 'components_7cbox/smart_display'
    spec = importlib.util.spec_from_file_location('checkout_screen_text_gen', component / 'screen_text_gen.py')
    gen = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(gen)
    codes = gen.languages()
    if 'en' not in codes:
        raise ValueError('Missing English translation resource')
    keys = [key for key, _ in gen.screen_pairs(gen.load('en'))]
    if not keys or gen.keys_header(keys) != (component / 'screen_text_keys.h').read_text(encoding='utf-8'):
        raise ValueError('Translation resources do not match upstream key header')
    for code in codes:
        language, definitions = gen.definitions(code)
        if language != code or not definitions:
            raise ValueError('Invalid translation: ' + code)
    return codes

def prepare(destination, source=ROOT, *, device_name=None, friendly_name=None):
    if device_name is not None and not re.fullmatch(r'[a-z0-9](?:[a-z0-9-]{0,29}[a-z0-9])?', device_name):
        raise ValueError('Invalid ESPHome device name')
    if friendly_name is not None and (not friendly_name.strip() or '${' in friendly_name or any(ord(c) < 32 for c in friendly_name)):
        raise ValueError('Invalid friendly name')
    destination = Path(destination)
    if destination.is_symlink():
        raise ValueError('Destination must not be a symlink')
    destination = destination.resolve()
    source = Path(source).resolve()
    if destination.exists() or destination.is_relative_to(source):
        raise ValueError('Destination must be new and outside source')
    original = (source / AFE).read_text()
    if original.count(REMOTE) != 1:
        raise ValueError('Unexpected audio source; refusing conversion')
    for component in ('esp_audio_stack', 'esp_afe'):
        if not (source / 'vendor/audio-stack/components' / component / '__init__.py').is_file():
            raise ValueError('Missing vendored component: ' + component)
    codes = verify_translations(source)
    destination.mkdir()
    try:
        for name in ('packages', 'components', 'components_7cbox', 'fonts', 'vendor', 'checkout'):
            shutil.copytree(source / name, destination / name, ignore=shutil.ignore_patterns('__pycache__', '.esphome', 'secrets.yaml', '.git'))
        shutil.copytree(source / TRANSLATIONS, destination / TRANSLATIONS)
        if verify_translations(destination) != codes:
            raise ValueError('Staged translation inventory differs')
        for name in ('LICENSE', 'NOTICE'):
            shutil.copy2(source / name, destination / name)
        (destination / AFE).write_text(original.replace(REMOTE, LOCAL))
        entry = destination / 'checkout/waveshare7cbox.yaml'
        if device_name is not None or friendly_name is not None:
            text = entry.read_text()
            if text.count('substitutions:\n') != 1:
                raise ValueError('Unexpected checkout substitutions')
            lines = ''
            for key, value in (('DEVICE_NAME', device_name), ('DEVICE_FRIENDLY_NAME', friendly_name)):
                if value is not None:
                    lines += f'  {key}: {json.dumps(value, ensure_ascii=False)}\n'
            entry.write_text(text.replace('substitutions:\n', 'substitutions:\n' + lines))
    except BaseException:
        shutil.rmtree(destination)
        raise
    return destination / 'checkout/waveshare7cbox.yaml'

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('destination', type=Path)
    parser.add_argument('--device-name', required=True, help='Existing ESPHome device name; preserve HA identity')
    parser.add_argument('--friendly-name', required=True)
    args = parser.parse_args()
    print(prepare(args.destination, device_name=args.device_name, friendly_name=args.friendly_name))
