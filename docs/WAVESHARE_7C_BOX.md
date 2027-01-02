# Waveshare ESP32-S3-Touch-LCD-7C-BOX

Exact model: ESP32-S3-Touch-LCD-7C-BOX, manufacturer Waveshare. Consult the [manufacturer documentation](https://docs.waveshare.com/ESP32-S3-Touch-LCD-7C-BOX) for schematics, pinout, hardware revisions and examples. Do not assume compatibility with similarly named panels.

## Scope and evidence

Board-specific work covers display/touch configuration, SDMMC, GPIO expansion, audio and memory/build compatibility. Preserve V0.59 firmware and V0.60 Manager as fallback references. V0.62 validated local configuration, local code generation and remote configuration at c9e67aaa7c8351232229dd169695197ce3def520; it did not establish a new target build or upstream Manager import.

## Integration path

Use the upstream own-board contract in OWN_BOARDS.md and board_file.py. Identify missing upstream components and submit minimal general-purpose fixes where necessary. Do not bypass import restrictions. A successful import alone is not full hardware validation. Retire the compatibility Manager only after verified operation with the original Manager. Keep existing firmware references and OTA paths until their consumers are migrated.

Prefer one active development branch, minimal CI and no redundant builds. Audit references before deleting branches, tags or images. Preserve original licensing and attribution.
