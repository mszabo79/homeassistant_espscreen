# Waveshare 7C-BOX upstream review

This temporary compatibility fork is not a replacement for Tessera. Target: ESP32-S3-Touch-LCD-7C-BOX only. Original project: https://github.com/MaxGramser/homeassistant_espscreen. Hardware reference: https://docs.waveshare.com/ESP32-S3-Touch-LCD-7C-BOX.

Review separately: shared smart_display memory/translation-unit changes; native SDMMC support; board-kit MDI metrics and license; board hardware package and GPIO expander; audio transport and AFE. Audio provenance is recorded in vendor/audio-stack/SOURCE.md, LICENSE and THIRD_PARTY_NOTICES.md. The initial extraction is n-IA-hane/esphome-intercom dev 6142e9f; this does not establish that later local changes are identical to upstream. Do not relax own-board import restrictions. Trusted hardware packages must be accepted by upstream before the original Manager can install this board. The tested toolchain is ESPHome 2026.11.2; upstream pin 2026.9.0 is not validated for this board.

Local build and image checks passed. Physical V0.63 behavior and deployed upstream Manager installation remain unverified. Keep legacy remote references and V0.59 fallback. Do not publish a Manager with stale preview artifacts. The existing remote package route is intentionally unchanged until a pinned, tested replacement is available.
