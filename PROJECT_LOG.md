
## V0.19 – 2026-12-31
V0.17 rollback checkpoint, 2026-12-31
ESPHome 2026.11.2 / IDF 5.5.6 / GCC 14.2.0. Config PASS; C++ compile FAIL sd_card.cpp:576 sdmmc_card_deinit undeclared. No linked or flashed firmware. V0.18 board ZIP experimental only. No local secrets or build cache intentionally included.
V0.19: remove unavailable sdmmc_card_deinit; retain volume/FATFS unregister, host deinit and caller-owned card free order; SPI unchanged. Manager bundle synchronized. 24 Python tests PASS, static release audit PASS (24 YAML), bash syntax PASS. Target build and hardware unverified; warnings deferred to isolate fix.

## V0.20 - GPIO expander API
Use direct CachedGpioExpander<uint16_t,16> with explicit input_port_ and digital_read_cache override, based on supplied ESPHome 2026.11.2 headers. Preserve Component lifecycle, I2C and startup masks. Both source and manager bundle updated. Target compilation and hardware validation pending. V0.19 archive unchanged.

## V0.21 – Xtensa literal range
V0.20: C++ compile reached linker; 666 dangerous relocation errors in seven functions. Board-local esphome.build_flags adds -mtext-section-literals in source, board kit and manager bundle. Upstream docs prefer splitting translation units; this is a scoped first experiment, not a verified target fix. Minimum local build version corrected to 2026.11.2. No target build or flash performed.

## V0.22 – linker repair
V0.21 log: 666 dangerous l32r relocations; native ESP-IDF explicitly ignored -mtext-section-literals. Removed ignored flag. Seven affected functions moved to six separate translation units on ESP_PLATFORM, retaining host inline bodies. Initialized graph slope array and enlarged page counter buffer. No feature removal. Target link and hardware not verified. Deprecation warnings remain.

## V0.23 – I2C diagnostic trial
V0.22 target compile/link PASS; hardware boot runs but I2C timeout on expander, RTC, touch and codec. Boot log starts at 11.383 s. Board-only 100 kHz trial, 8192-byte INFO boot log buffer, three post-boot read-only expander diagnostics at 20 s intervals; GPIO levels sampled without reconfiguration. Root and manager bundle synchronized. No bus recovery or scan replay implemented; target compile and hardware unverified.

## V0.26 – 2027-01-01: 7C-BOX internal RAM headroom
V0.23 user reports LCD working after power-cycle; subsequent log has no SCL recovery failure, but 320 allocation failures, internal low 1420 B, SD ESP_ERR_NO_MEM and network watchdog restart. Exact I2C root cause remains unknown. Preserve V0.23 I2C, RGB, framework, network and application logic. Enable existing AFE feed/fetch bridge PSRAM options (24608 + 8224 B measured payloads; internal fallback possible), reduce LVGL draw buffer 25% to 12%, disable 8192 B boot log buffer. No DMA or task stack policy changes. PSRAM contention, audio/display stability, actual heap gain and target build unverified. Board kit synchronized for affected settings where present. Static audit 24 reachable YAML, 26 Python tests, shell syntax checked. No target firmware generated locally.

## V0.27 – 2027-01-01: dual mono candidate
V0.26 target build PASS, user confirms display, touch, SD, battery, HA, Wi-Fi (provisional), clean left audio, right silent. One media restart; investigate only on recurrence per user. OrigoPanel V0.12 actual YAML uses mono TDM slot 0 and ES8389 register 0x44 masked route (0xCF | 0x10). Apply same read/modify/write/readback in local 7C-BOX amplifier-start callback after codec startup, before amp enable; leave stereo experiment untouched. No new generic application or manager edits. Upstream own_board.py check fails missing hardware/waveshare-7c-box.yaml; expanded local check passes, but imported key own-waveshare7cbox differs from firmware ID. Development profile not for installation. Inherited upstream differences listed in diagnostics/7cbox-board-import/UPSTREAM_DIFF.txt; cannot claim original source byte-identical. No further memory changes without V0.26 heap evidence. Target build and physical route unverified.

## V0.28 – 2027-01-01: read-only upstream regression guard
Added tools/check_7cbox_upstream.py and a measured baseline inventory of the supplied original archive (3206 files, 24 inherited changes, zero missing). Guard checks hashes of inherited changes as well as file lists. No firmware, hardware, application or manager code changes relative to V0.27. 28 Python tests and 24 YAML audit PASS. Original board import remains blocked; no fake profile or OTA workaround. Target compile unavailable locally. V0.27 dual-mono remains the only pending functional firmware change versus V0.26.

## V0.29 — 2027-01-01 — upstream review export
Added a read-only exporter for hardware/build delta review against the supplied upstream ZIP. Existing upstream changes are explicitly separated in the manifest from additions; Screen Manager files excluded. Export is not an installable profile or a firmware. No runtime source changes versus V0.28. Original manager registration remains blocked pending upstream support. Existing V0.27 dual-mono change still requires target build and physical validation. Do not flash V0.29 solely for this tooling.

## V0.30 – Native mono restoration (2027-01-01)
Restored original audio-player.yaml byte-for-byte in root, board_kit and firmware bundle. Archived experimental stereo entry and graph; stereo build fails closed. No change to own DAC dual-mono callback, hardware transport, LCD, touch, IO, SD, AFE or memory settings. Upstream inventory 24 -> 22 changed, zero missing, zero new changes, remaining hashes identical. 28 Python tests and 24 reachable YAML audit passed; shell syntax passed. Target compile and physical verification pending. Native board registration remains blocked; no manager install or flash recommended solely for this checkpoint. Single media reboot deferred until recurrence.

## V0.31 – 2027-01-01
- Local checkout entry and legacy audio alias now use the same local mono stack as the canonical checkout. Remote generated package remains an upstream integration candidate, not a supported deployment route. Regenerating entries may overwrite the local alias; regression test detects this.
- Added three static regression tests for local entry parity, alias target and local AFE PSRAM configuration. 31/31 tests PASS; release audit 24 reachable YAML PASS; upstream baseline exact match (22 inherited differences, zero missing); shell syntax PASS.
- No changes to canonical firmware, SDMMC, CH32V003, display, manager or original Tessera files. No target build or physical test. Native board registration remains blocked. SDMMC separation deferred because smart_display detects the sd_card component by name and a rename would require application integration changes. Do not flash merely for this release.

## V0.32 – 2027-01-01: hardware source lock
- Compared 117 selected hardware/driver/configuration files directly against V0.26 ZIP: 116 identical; only local audio transport differs (inherited dual-mono route).
- Added reviewed snapshot SHA-256 lock and integrated it plus existing bundle audit into local build script. Intentional hardware changes require review and explicit manifest refresh. No firmware source changes relative to V0.31.
- Offline: 33/33 Python tests, 117/117 source hashes, 24 reachable YAML bundle audit, upstream baseline comparison and bash syntax PASS. ESPHome executable unavailable; no target compile or physical test. Original Screen Manager registration remains unresolved; no unsafe board alias or import bypass.

## 2027-01-01 — V0.33 consolidated local build candidate
- V0.32 baseline: 33 host tests, 117 hardware hashes, 24 reachable YAML, bundle parity PASS.
- Own ES8389 callback now uses the same write_readv write transaction as codec_dev_backend.cpp and reports already-correct routing. No change to register mask, amplifier behavior, PCM format, LCD, touch, SD, I2C or memory settings. ESPHome 2026.11.2 i2c_bus.h from I2C_COMPARISON.zip confirms ERROR_OK and write_readv signature; prior write wrapper was equivalent.
- Actual YAML lambda compiled and executed on host with mock bus: all 256 initial register values, three transaction failure points, mismatched readback, stereo bypass. 34/34 Python tests PASS, hardware lock 117/117, YAML 24/24, bundle parity, upstream baseline PASS (22 inherited differences unchanged).
- Local build candidate only: remote packages/waveshare7cbox.yaml still references upstream missing custom components; do not use original Screen Manager to build/update this panel. Native board registration remains blocked. No target compiler or physical verification here. V0.26 remains rollback. One consolidated local target build recommended before upload; no repeated physical tests until successful build. Reboot investigation only if recurrence.

## V0.34 – 2027-01-01: internal heap pressure candidate
User log: Wi-Fi 1700-byte allocations fail with 3820–5384 internal free; loopTask 1630-byte failure with 12508 internal free; 331 failures. Exact capability masks logged (0x1800, 0x80C). Reduce board LVGL buffer 12% to 6% (nominal 46080 bytes reduction; actual placement/rounding unverified). Enable existing local audio stack buffers_in_psram for CPU staging, leave DMA and task stacks unchanged. Preserve AFE rings, dual mono, Wi-Fi/LWIP, LCD timing, I2C, SD. Add 30-second capability-specific free/largest/minimum heap logs, no allocation probes. Board kit retains its previous hardware settings plus diagnostic. No upstream source changes; inherited deviations remain. Tests: 35 Python tests PASS, 24 YAML reachability/bundle audit PASS, 117 hardware hashes PASS, upstream baseline PASS, bash syntax PASS. Target build and physical stability not tested; PSRAM bandwidth and rendering performance are risks. Native manager registration unresolved. Compile local mono only; retain V0.26 rollback. Compare heap snapshots under same layout and audio/VA, reject persistent allocation failures or display jitter.

## V0.35 – 2027-01-01: target I2C pointer compile correction
BUILD_V034.log contains exactly three error diagnostics, all in own ES8389 callback (lines 59,70,71): generated id(touch_bus) is IDFI2CBus* const, not an object. Use auto *bus and bus->write_readv in all three package copies. Correct host mock to expose a const pointer, matching target ID semantics; previous mock incorrectly exposed an object. No route, memory, original application or manager behavior changes. 35/35 host tests, 117 hardware hashes, 24 YAML audit and shell syntax PASS. Target build and physical verification pending; use incremental build in existing V0.34 tree if desired. Native board registration remains unresolved.

## V0.36 – 2027-01-01: consolidated internal/DMA heap recovery candidate
- BOOT_V035: Wi-Fi init ESP_ERR_NO_MEM, 4/10 RX buffers; I2S RX DMA allocation fails. At 30s internal free 18188, DMA free 10400/min 600, PSRAM free 10659652. SD and I2C work. AFE runtime ring allocation internal delta only 244 B. Exact regression cause not isolated.
- Compared V0.26/V0.35 packages and vendor sources: vendor identical; five package files differ, including restored original mono audio-player. Preserve original application, Wi-Fi defaults, RGB timing, codec route, AFE and SD.
- Board-specific LVGL draw buffer 6% -> 2% (nominal 30720 B reduction if allocated internally at requested size); audio task stack PSRAM (documented 8192 B stack); I2S descriptors 6 -> 4 with automatic frame alignment and processor queue floor retained. Actual savings, display performance, PSRAM task timing and audio underruns require target validation. No target build performed here.
- Acceptance: Wi-Fi init and HA connection, I2S startup, no new allocation failures, stable display and duplex audio, both speakers, SD. Native manager identification remains unresolved.

## V0.37 — 2027-01-01: board-only PSRAM draw buffer recovery
- V0.36 physical log: Wi-Fi 9/10 RX buffers, ESP_ERR_NO_MEM; I2S TDM 4x256 starts, DAC 0x10 verified; SD ESP_ERR_NO_MEM; steady internal 8708 B, DMA 920 B, largest DMA 544 B, DMA minimum 148 B.
- Both 7C-BOX board profiles now request 50% LVGL draw buffer (384000 B RGB565), following original docs/ADDING_A_BOARD.md. Expected PSRAM placement; actual ESPHome 2026.11.2 allocator source and runtime placement not verified. No guaranteed saving.
- Board-only boot heap snapshots at priorities 799, 249, 199, -99; actual component ordering to be checked in target log. Existing periodic diagnostics retained.
- V0.36 audio, LCD timings, Wi-Fi, SD, original application and manager unchanged. Origo V0.12 YAML confirms existing PSRAM instruction/rodata options; no additional unverified SDK changes.
- Offline tests 35/35, hardware lock 117, reachable YAML 24, upstream baseline comparison PASS. Target build and physical validation pending.

## V0.38 — 2027-01-01: linker regression recovery
- BUILD_V037.log: 24 dangerous l32r relocations in runtime_tiles::saver_follow(); link failed. Remove four added boot lambdas by restoring all three board hardware YAML copies byte-for-byte from V0.36. Keep 50% LVGL buffer and all V0.36 audio settings. No original application or manager edits.
- 35/35 host tests, 117 hashes, 24 YAML reachability/bundle parity, upstream baseline and shell syntax PASS. Target build unavailable here; linker recovery and actual PSRAM placement remain unverified. Native manager identification remains unresolved.

## V0.39 — RGB jitter A/B diagnostic candidate (2027-01-01)
- V0.38 target build and physical boot successful; user confirms both speakers clean/equal, intermittent single-frame jitter even without playback; voice not tested. BOOT_V038: idle internal 62204 B, DMA 54416 B; playback minimum internal 17328 B, DMA 9540 B. Preserve LVGL 50%, audio, DMA geometry and all panel timing defaults.
- Reviewed exact ESPHome 2026.11.2 mipi_rgb.h/.cpp and ESP-IDF v5.5.6 esp_lcd_panel_rgb.c (official repositories). MipiRgb loop requests restart continuously; IDF restart sets need_restart, consumed at VSYNC. IDF source explicitly warns restart can itself cause single-frame desync; automatic EOF-count recovery remains when forced requests stop (CONFIG_LCD_RGB_RESTART_IN_VSYNC disabled). No proof this is the observed cause yet.
- Own hardware YAML only: two nonpersistent diagnostic selects for requested PCLK 14/16/18/20 MHz and ESPHome default vs IDF automatic recovery. Boot remains 16 MHz and default restart. Uses standard C++ protected member pointer access, no downcast or layout assumption; depends on exact ESPHome protected member API, target compilation pending. PCLK request accepted is not measured frequency. No panel maximum verified; higher settings experimental, restore 16 MHz if unstable. Reboot restores baseline LCD policy. No changes to original application, manager, or driver.
- I2C default 400 kHz based on prior OrigoPanel V0.12 configuration; individual peripheral timing and physical bus margins not independently verified. Override BOX_I2C_FREQUENCY to 100kHz in checkout substitutions if needed; requires rebuild. No live I2C driver manipulation.
- DMA bounce buffers fixed at 10 lines in ESPHome, 32000 B total. No enlargement: playback DMA minimum only 9540 B; IDF requires exact frame/bounce divisibility. No forced VSYNC SDK option. Exact panel datasheet unavailable.
- Test sequence: 16 MHz/default vs 16 MHz/automatic, then 14/18/20 MHz individually under automatic policy, idle and identical playback/page switching. Observe jitter count per 5 minutes, note persistent shift, return to baseline or reboot if needed. Verify I2C expander, touch, RTC, codecs and battery if fitted. No firmware upload until target build passes.

## V0.40 – target compile correction
BUILD_V039.log: main.cpp.obj failed at hardware YAML line 200: MipiRgb* const cannot convert to Panel&. Explicit dereference in all three hardware YAML copies. Host test now models generated pointer and ESPHome member-access rewriting. No other hardware or upstream changes. Target build and physical validation pending.

## V0.41 – RGB jitter isolation
V0.40 physical report: jitter persists at 14 MHz, with IDF recovery selected, and without media. BOOT_V040: I2S initialized, dual mono 0x10, WiFi/SD ready, final DMA minimum 19936 B. No timestamped jitter events. Origo V0.12 source compared: same RGB pins, porch/pulse timings, PCLK 16 MHz, octal PSRAM 80 MHz, 64-byte cache lines. Tessera additionally uses IRAM-safe RGB ISR. No evidence justifying a timing change. Added vendor-native processor bypass and VAD diagnostic switches, nonpersistent boot defaults ON/OFF respectively, and 15-second actual audio state log. VAD off can release the background consumer; other mic consumers may keep I2S active. No forced stop, no claim of full audio isolation unless stack/mic/speaker all report zero. No DMA enlargement: 15-line buffers would consume another 16000 B of the observed 19936 B minimum DMA reserve; exact runtime impact unverified. No private IDF counters or SDK changes. Original application, manager and vendor unchanged. Target build and physical validation pending.

## V0.42 – remove temporary diagnostics (2027-01-01)
User requires minimal diagnostics, retaining runtime LCD clock and restart controls. Restore V0.40 audio transport and AFE verbatim in all three package copies. Remove periodic heap and I2C probes and unused expander diagnose_bus implementation/declaration. Keep native debug, DAC verification, 400 kHz I2C, 50% LVGL, original LCD defaults and both runtime LCD controls. OrigoPanel PROJECT_LOG V0.12.5 reports stable display after removal of periodic PSRAM heap traversal; causality not established. No new cache/DMA tuning, no manager changes. Physical jitter and actual PCLK measurement remain open. Target build not available locally. Host tests 37/37, hardware hashes 117/117, YAML parity 24/24, upstream baseline unchanged.

## V0.43 — offline catalogue review, no firmware change (2027-01-01)
V0.42 target build and physical boot passed. User confirms jitter eliminated, both speakers work, playback stable, 20 MHz setting stable and smooth but no perceptible speed gain established. BOOT_V042 spans 20 minutes, native panel dry counter zero, final internal 42864 B, minimum 25196 B, PSRAM 9717424 B. PCLK request accepted, not instrumentally measured. Preserve all runtime sources byte-for-byte. Refresh review-only board profile to actual V0.42 configuration and correct validation claims; add read-only catalogue comparison. Original upstream catalogue lacks waveshare7cbox; local catalogue has correct 800x480 7-inch shape. No safe native manager install established, no OTA authorization. Battery/RTC/voice require physical verification. No rebuild or flash required for this offline release.

## V0.44 — standalone deployment preparation (2027-01-01)
V0.42 physical evidence: user confirms no jitter at 16/20 MHz, stable music and both speakers. BOOT_V042 records zero panel dry events through 20 minutes, minimum internal RAM 25196 B. No firmware changes in V0.44. Added create-only standalone ESPHome profile generator using existing secret references, explicit device identity, local bundle, refusal of existing YAML and mismatched bundle. This is not a native upstream Manager import and does not fix CYD fallback. No automatic upload. Existing credentials must match the target; config validation on user's ESPHome remains required. 39 host tests passed; 117 hardware hashes and 24 YAML audit passed. VA, battery and RTC still need physical validation.

## V0.45 — upstream catalogue candidate (2027-01-01)
Added offline review-only catalogue generator and two tests. Exact original upstream archive: 108 board shapes; candidate adds waveshare7cbox as 109th, preserves every existing shape and YAML entry, records original hashes. Refuses existing board and output overwrite. Candidate is not installable: upstream hardware dependencies and remote build remain unqualified; do not replace live Manager catalogue. No runtime source changes. 41 host tests, 117 hardware hashes, 24 YAML reachability/bundle parity and accepted upstream difference inventory PASS. No target build or flash required. V0.42 remains physical reference. VA/battery/RTC require hardware evidence. Existing inherited upstream deviations remain, not newly introduced.

## V0.46 — remote deployment gap audit (2027-01-01)
Read-only comparison of both 24-YAML include graphs, original Tessera archive and pinned 6ffa32df audio archive against V0.45 local sources. 22 required source paths absent upstream (includes local checkout and local-only files, not a minimal PR list), 11 existing source differences. Vendor audio differs in five existing files and adds codec_tx_map.h. Remote transport lacks local PSRAM staging/task stack, four DMA descriptors and verified DAC callback; remote path is not equivalent to physical V0.42. Added reproducible audit, JSON evidence and two static tests. 43 host tests, 117 hashes, 24 YAML/bundle parity, inherited upstream baseline and shell syntax PASS. No runtime source changes, no target compile (ESPHome unavailable), no remote install or OTA authorization. Next actual integration requires reviewed publication of compatible audio and board sources, plus target validation; physical VA/battery/RTC remain open.

## V0.47 — canonical audio transport review (2027-01-01)
- V0.42 physical evidence: user confirms stable display at 20 MHz, both speakers and music playback; BOOT_V042 reports zero panel starvation, final internal free 42864 B, minimum 25196 B. Actual PCLK not instrument-measured.
- Added offline transport candidate exporter: exact verified local transport except AFE include name, AFE body without unresolved external source, exact vendor component snapshot with SHA256 manifest. Deliberately non-installable fragments; no OTA authorization. No firmware or Manager source changed.
- 44 unittest tests PASS; 117 hardware hashes PASS; 24 reachable YAML and bundle parity PASS. Target build, immutable remote publication and upstream acceptance remain unverified. Keep V0.42 on hardware.

## V0.48 – combined upstream review (2027-01-01)
- Added `tools/prepare_7cbox_full_review.py`: combines catalogue and transport candidates, exact before/after inherited component evidence and board-specific hardware. Refuses output if firmware tree differs from V0.42; exclusive output creation. Review only, no OTA authorization.
- Actual checks: 44 existing regression tests passed, 117 hardware hashes, 24 reachable YAML and bundle parity, accepted upstream difference inventory and shell syntax passed. No ESPHome target build or physical test performed. Existing Manager modifications inherited, excluded from review payload; no new application changes.
- Native registration still blocked by upstream acceptance, immutable published sources and target validation. Keep V0.42 installed.

## V0.49 — isolated upstream source candidate
Assembled original upstream archive plus board-specific files, vendored audio snapshot and 12 inherited component compatibility changes (not newly edited). Two catalogue data files changed; Manager executable code untouched. Remote AFE locator uses same repository and GITHUB_REF as board components; publication and immutable ref qualification pending. Initial dependency walk found missing RTC package pcf85063.yaml; included working local copy. Final static walk: 24 YAML files, 14 existing files changed, 70 added. Existing 44 host tests, 117 hardware hashes and 24 YAML bundle parity PASS. No target build or deployment. V0.42 remains hardware reference. Candidate is review-only; shared compatibility changes need upstream approval and cross-board regression, generated catalogue/entry consistency still needs validation. No changes to working firmware source.

## V0.50 – 2027-01-01
Isolated upstream candidate: original entry generator regenerated own_board and checkout; board-kit regenerated (8 files); original shape_of generated 7C metadata and both entry aliases added. Native installation_yaml accepted waveshare7cbox and selected correct package. No Manager Python edits. Three targeted catalog tests passed, one failed because original suite assumes uniform ESPHome floor (core 2026.11.1, board 2026.11.2). Full shapes generator timed out; full catalog test run incomplete. No target build or OTA. V0.42 runtime remains unchanged.

## V0.52 – isolated local checkout
Local checkout previously fetched unpublished audio from GitHub. Added create-only staging tool; only staged AFE source changes to local vendor path. Shared component relocation rejected because it changed 13 other board entries. 15 targeted tests PASS; 37 board entries and 145 board-kit files match. No target build or publication; V0.42 remains on device. Existing version-floor test conflict remains.


## V0.54 – board-scoped echo capability
Restored upstream hw_build.py byte-for-byte; moved HW_ECHO_CANCEL to the 7C-only AFE package platformio_options.build_flags (same mechanism as upstream core). Board-kit synchronized. Target build required to confirm macro propagation. 29 targeted tests PASS, 37 entries and 145 board-kit files PASS; original uniform version-floor test FAIL (2026.11.2). No flash or publication. Remaining shared SD and linker fixes retained.

## V0.55 – remote cache consistency and compile-only handoff
- Own AFE external source now uses refresh: 0s, matching the generated remote core source; same repository and GITHUB_REF. Prevents indefinite reuse of a stale mutable-branch audio cache. Not an atomic revision guarantee; immutable published revision still required.
- Synchronized board kit and local checkout converter; added regression for source/ref/refresh parity. No original application or Manager source changed. No runtime audio settings changed.
- 32 targeted unittest tests passed (including native discovery, local checkout, HW, globals, audio variants, ES7210 and AEC startup, board declarations). Entry generator 37 boards PASS; board kit 145 files PASS.
- Added Hungarian compile-only handoff. ESPHome executable absent here; target validation/build not run. Existing uniform-floor test conflict and full regression remain open; inherited SD and linker modifications retained. No flash authorized.
# V0.57 Manager integration — 2027-01-01

Append this record to the existing cumulative PROJECT_LOG.md when applying the patch.

Firmware reference: published V0.56 commit 9994b4d8a2dd31d894ded90d9ef5bd142824961c; upstream 240874417, Tessera firmware 0.88.0. No firmware source or hardware YAML changes in this patch.

Changes: board-specific source module, installation YAML routing, exact fork/package recognition in profile metadata, ESPHome base image 2026.11.2, regression assertions. Other boards retain original release routing. Fork package is pinned to the V0.56 commit, including GITHUB_REF. Existing profiles are not rewritten by this patch. New installation profiles still generate new credentials; do not use that workflow for the existing panel.

Offline evidence: local V0.56 candidate (not a fresh clone of the published commit), 10/10 7cbox tests, language region 13 pass/1 skip, Wi-Fi hotspot 9 pass, board entries 37 and board kit 145 checks pass. Patch reverse-check passed. Docker unavailable; base image digest, image build, dependency compatibility, remote package resolution and HA deployment not tested. Existing profile association and migration require actual HA configuration evidence. No claim of full regression or release readiness.

### V0.57 validation update

- ESPHome 2026.11.2 base image pinned by SHA256.
- AMD64 Manager Docker build: PASS, all 17 steps.
- Python dependencies, syntax and board catalog: PASS.
- Isolated Manager server: HTTP 200, health endpoint OK.
- Existing upstream development mode used without source changes.
- ARM64 build and real Supervisor integration remain unverified.
- Existing configuration migration and profile association remain open.
- No firmware compilation or flashing performed.
- Local Docker environment removed after validation.

### V0.58 deployment candidate — 2027-01-01

- V0.56 firmware remains pinned at 9994b4d8a2dd31d894ded90d9ef5bd142824961c. V0.57 Manager GitHub Docker workflow #1 at c81094b reported Success (2m32s); prior AMD64 isolated server PASS. No physical firmware change.
- Added separate tag-triggered publication workflow with per-architecture Supervisor labels, ESPHome version check, import and catalog checks, isolated HTTP health check before pushing each image. Original workflow and application code unchanged. Added distinct add-on name, manual boot and architecture-specific GHCR image reference; retained upstream app version and slug (repository hash separates apps).
- Offline checks: YAML parse, architecture mapping, tag trigger, patch apply and reverse check PASS against local candidate config. Exact remote V057 commit not fetched. No new container build, registry publication, Supervisor installation or migration tested. Public distribution requires license review of actual image/base and source obligations; no firmware binary publication authorized. Tag must not be pushed until cleared.
- Original docs/RELEASING.md confirms separate data, shared ESPHome folder and port conflict; docs/PAGES.md confirms layout export excludes connection credentials. Startup may restore missing override YAML even with no release channel (firmware/edits.py). Backup shared configuration before start. Do not copy entire add-on data or generate new keys. Native layout import is a draft; review grid before save/send. Existing local YAML profile shape still unknown.

### V0.58 R2 — native Supervisor installation

- V058 review identified shallow Git history and partial multi-architecture publication risks. Full base-image redistribution rights and corresponding-source obligations remain unverified. Removed the new publication workflow and GHCR image reference instead of distributing unreviewed binaries. Original Tessera Docker workflow and V057 application code remain unchanged.
- Retained separate app name, sidebar title, manual boot and both supported architectures. Supervisor builds locally using the existing pinned Dockerfile. No new laptop tools, firmware builds or flashing required.
- Offline checks: patch apply/reverse and git diff --check PASS on reconstructed V058 deployment files; parsed config identical except removed image reference. Actual Supervisor installation and free-space requirement not verified. Prior GitHub Docker workflow success is retained as build evidence, not a deployment test.
- Deployment gate: verified off-device backup, layout exports, sufficient free storage, old Manager stopped with watchdog disabled before new Manager starts. Shared ESPHome configuration must be preserved; no new credentials or automatic firmware updates. Existing profile association remains unverified.

### V0.59 — 7C-BOX OTA memory candidate (2027-01-01)
- V056 remote build ESPHome 2026.11.2 / IDF 5.5.6 PASS; image 5370096 bytes, config hash 357a98ad. OTA authentication and preparation PASS, TCP/UDP failed. Serial evidence: 166–168 s OTA timeout, internal heap minimum 928 B, Wi-Fi 1700 B allocation failure with 3732 B internal free, 2094 failures since boot, PSRAM 9739020 B, loop stack minimum free 7764 B. No reset trace in supplied serial segment; user observed apparent restart. Cause of initial memory pressure not proven.
- Board-only loop stack 16384 -> 14336 (2048 B static saving expected, estimated remaining stack margin 5716 B for observed workload, not worst-case proof); existing vendor CPU scratch placement option feed_buf_in_psram enabled (conditional allocation, no guaranteed saving). Native ESPHome safe-mode button for maintenance fallback; no custom OTA handler or diagnostics. Wi-Fi buffers, LCD DMA, clocks, AFE algorithm, DMA buffers and shared Tessera code unchanged. Safe mode is not proof of normal OTA reliability.
- Offline checks against archived V056 candidate: patch apply/reverse check PASS, 10 existing checkout/native integration tests PASS, 37 generated entries and 145 board kit files match, YAML structural checks PASS. Exact V058 branch and target toolchain not available in runtime; no target build, full ESPHome validation or hardware test performed. V056 remains rollback reference. Do not publish binaries. No Manager reinstall required for existing profile; new install wizard remains pinned to V056 until explicitly updated later.

### V0.59 — CI compatibility fix

- Restored the original upstream Dockerfile FROM syntax.
- Preserved ESPHome 2026.11.2 and its exact SHA256 digest.
- Local Dockerfile parsing, Preview/CI version extraction,
  prebuilt image extraction and git diff checks passed.
- Original workflows and application code remain unchanged.
- No firmware or hardware configuration changes.
- GitHub Actions end-to-end verification remains pending.
- No firmware rebuild, flashing or Manager reinstall required.

## V060 - Stable Manager integration (2027-01-01)

### Validated V059 firmware
- Firmware revision: 3e91ee76b02fb43e92af11fb6578decc4a74ae4c
- ESPHome 2026.11.2, Tessera firmware 0.88.0.
- Target compilation and USB installation: PASS.
- LCD operation at 20 MHz: PASS.
- Both speakers and media playback: PASS.
- Touchscreen, SD card, Wi-Fi and HA connection: PASS.
- Normal OTA update: PASS.
- Automatic HA reconnection after OTA reboot: PASS.
- USB serial monitor disconnected during the expected reboot.
- Safe mode OTA, acoustic microphone validation, battery
  and RTC remain untested.

### Observed internal RAM improvement
- Boot: 80688 -> 86776 bytes free.
- Layout loaded: 60428 -> 64364 bytes free.
- Media playback: 32020 -> 39756 bytes free.
- Before successful OTA: 49300 bytes free.
- Minimum observed before OTA: 31168 bytes.
- Minimum remaining loop stack before OTA: 9012 bytes.
- Measurements were taken under comparable but not identical
  workloads. OTA transfer memory minimum was not captured.

### Manager integration
- Default 7C-BOX firmware revision updated to validated V059.
- Existing pinned profiles remain protected from upstream
  release changes.
- Other board version handling remains unchanged.
- No firmware runtime changes.
- No additional diagnostic functions.
- No firmware rebuild or reflash required.

### Local regression verification
- Native integration and checkout tests: 12/12 PASS.
- Board entries: 37/37 PASS.
- Generated board kit: 145/145 PASS.
- Git diff check: PASS.
- Initial test import failure resolved by activating the
  existing .venv-tessera-test environment (aiohttp 3.14.5).
- Raw hardware logs retained locally, excluded from publication.

### Remaining limitations
- V060 Manager deployment has not been physically tested.
- Full upstream compatibility of inherited shared component
  changes remains unverified.
- No upstream pull request submitted.

## V061 - Board-specific component isolation (2027-01-01)

- Stable firmware reference: V059.
- Stable Manager reference: V060.
- Original shared SD and Smart Display components restored
  byte-for-byte to upstream reference 240874417.
- Board-specific components isolated under components_7cbox.
- Isolated SD sources: 6/6 identical.
- Isolated Smart Display sources: 405/405 identical.
- Isolated GPIO sources: 4/4 identical.
- Independent source audit: 415/415 PASS.
- Remote and local component routing updated.
- Other generated board configurations unchanged.
- Native integration and checkout tests: 12/12 PASS.
- Board entries: 37/37 PASS.
- Generated board kit: 145/145 PASS.
- No intentional firmware runtime behavior changes.
- No new diagnostic functions.
- Manager default firmware remains pinned to validated V059.
- Separate development branch preserves stable V060.
- Actual ESPHome component loading, target compilation,
  WASM compatibility and hardware validation remain pending.
- Full component copies are an interim isolation strategy,
  not the final upstream architecture.

## V0.63 – scope clarification and documentation

Original goal remains full 7C-BOX integration with the unmodified upstream Manager. The fork is temporary. V0.62 remote audit passed at c9e67aaa7; local code generation passed previously. No new target build or hardware test claimed. Minimize branches, duplicated components and CI resources; retain working fallback references. Documentation-only change; dependency audit and upstream import implementation remain open.

## V0.63 consolidated build evidence (2027-01-02)

User-reported target build PASS, ESPHome 2026.11.2, 5,368,440 bytes image, 209,063 bytes DIRAM. MAP/BIN audit PASS: font range 0x1000..0xc60dd, two low-address segments, checksum valid. Local own-board ZIP import and profile generation passed. Shared smart_display and sd_card sources consolidated. Local staging no longer copies the legacy isolated component tree. Remote legacy routes retained; no physical V0.63 test or upstream acceptance yet. Preview artifacts may be stale; do not release a Manager from this branch without rebuilding and validating them.
