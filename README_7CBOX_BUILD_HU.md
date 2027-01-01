# 7C-BOX – V0.56 fordítási ellenőrzés (feltöltés nélkül)

A V0.42 marad a panelen. Ez a jelölt nem OTA-kiadás. ESPHome 2026.11.2 szükséges a korábbi igazolt környezet reprodukálásához. Az eredeti Manager 2026.11.1-es környezetében a board szándékosan nem választható.

A repository gyökeréből, a meglévő ESPHome virtuális környezetben:

```sh
esphome version
python3 tools/prepare_7cbox_checkout.py ../tessera-7cbox-v056-local --device-name MEGLEVO-NEV --friendly-name 'Meglévő megjelenítési név'
```

A MEGLEVO-NEV helyére a tényleges, kisbetűs ESPHome eszköznév kerüljön. A meglévő öt kulcsot tartalmazó secrets.yaml fájlt helyben másold az új checkout könyvtárba; ne küldd el. Ezután:

```sh
cd ../tessera-7cbox-v056-local
set -o pipefail
esphome config checkout/waveshare7cbox.yaml > CONFIG_V056.private.log 2>&1
# Csak sikeres config után:
esphome compile checkout/waveshare7cbox.yaml 2>&1 | tee BUILD_V056.log
```

A config napló titkokat tartalmazhat; ne oszd meg. A build naplót is ellenőrizd megosztás előtt. Nincs run, upload vagy OTA parancs. A fordítás internetes IDF-függőségeket igényelhet; a helyi Tessera és audio komponensek nem a GitHub-ról töltődnek. A build sikeressége még nem fizikai validáció. A távoli csomaghoz publikált, közös, lehetőleg változtathatatlan Git-revízió szükséges; a refresh egyezése önmagában nem atomi verziórögzítés.

A V0.55 már előkészített helyi könyvtára is javítható új checkout és teljes tiszta fordítás nélkül. A V0.56 candidate könyvtárából (a célútvonalat ellenőrizd):

```sh
mkdir -p ../tessera-7cbox-v055-local/screen_manager
cp -an screen_manager/translations ../tessera-7cbox-v055-local/screen_manager/
python3 -c 'from pathlib import Path; from tools.prepare_7cbox_checkout import verify_translations; print(verify_translations(Path("../tessera-7cbox-v055-local").resolve()))'
```

Csak sikeres ellenőrzés után futtasd újra az `esphome compile checkout/waveshare7cbox.yaml` parancsot a régi helyi könyvtárban. Ne töröld a build cache-t első lépésként. Ha a generált main.cpp továbbra is üres nyelvi táblát tartalmaz, a konfigurációs cache újragenerálása szükséges; a teljes build törlése csak végső esetben.
