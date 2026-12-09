# Ground truth: embedded projects

Four real projects, one per ecosystem, pinned in `pins.json`. This file was written by
hand from their files before any scanner was run on them. If a row is wrong, correct it
and say why; do not change a row because of what a tool reported.

## How a tool is scored

Every component a tool reports is matched against one row of the project's tables.

| Tier | Meaning | Missing it | Reporting it |
| --- | --- | --- | --- |
| `firmware` | Third-party code that goes into the firmware image | a miss | correct |
| `declared` | Named in a manifest, not shown by the tree to be in the image | a miss, counted separately | correct |
| `tooling` | CI, documentation, test or development environment | a miss, counted separately | correct |
| `neutral` | Real, but the tree cannot settle it or it is not clearly a component | nothing | nothing |
| `wrong` | Not a dependency of this project | nothing | a false positive |

A reported component that matches no row is listed in the results and checked by hand
before it is called a false positive.

Names are compared without case. A leading `v` on a version is ignored.

Versions:

- Where a row gives accepted versions, a reported version is correct only if it is one
  of them.
- `none` means the tree states no version. Reporting no version is correct. Any version
  is listed as unsupported and checked by hand.
- `constraint X` means the tree states a range only. Reporting no version or the range
  as written is correct. An exact number is a guess.

Where a tool needs an SDK or a build to run, the results say so next to its numbers.

## esp-idf

`ludodefgh/esp32-blemesh2mqtt`: a BLE Mesh to MQTT bridge.

| Tier | Component | Accepted names | Accepted versions | Evidence |
| --- | --- | --- | --- | --- |
| firmware | ESP-IDF | idf, esp-idf, espressif/esp-idf | 5.5.0, 5.5 | `dependencies.lock` |
| firmware | esp_littlefs component | joltwallet/littlefs, joltwallet__littlefs, esp_littlefs, joltwallet/esp_littlefs | 1.20.0 | `dependencies.lock`, committed under `managed_components/` |
| firmware | littlefs | littlefs, littlefs-project/littlefs | 2.11, and any 2.11 patch | `managed_components/joltwallet__littlefs/src/littlefs/lfs.h` (`LFS_VERSION 0x0002000b`) |
| tooling | actions/checkout | actions/checkout | v4 | release workflow |
| tooling | actions/setup-python | actions/setup-python | v5 | release workflow |
| tooling | softprops/action-gh-release | softprops/action-gh-release | v1 | release workflow |
| tooling | actions/upload-artifact | actions/upload-artifact | v4 | release workflow |
| tooling | ESP-IDF container image | espressif/idf | release-v5.5 | `.devcontainer/` |
| neutral | ESP-IDF fork the release workflow builds with | ludodefgh/esp-idf | ble-mesh-fixes | release workflow, README; the commit is not recorded |
| neutral | Parts of ESP-IDF named by the build | mbedtls, mqtt, esp-mqtt, json, cjson, bt, nimble, bluedroid, freertos, lwip | none | `main/CMakeLists.txt`; their versions live inside ESP-IDF |
| neutral | Python packages the scripts import | paho-mqtt, pyserial, pyyaml | none | `tools/`, `test/`, `main/offline_resources/`; no manifest declares them |
| neutral | Container and release tools | nodejs, npm, udev, esptool | none | `.devcontainer/Dockerfile`, release notes |
| neutral | ESP-IDF example code used by the test firmware | example_init, protocol_examples_common | none | `test/firmware/` |
| wrong | The project itself or one of its folders | esp32-blemesh2mqtt, main, sig_companies, sig_models, hsl_server, onoff_server, provisioner | | |

Where a bare `littlefs` is reported, it counts for the esp_littlefs component when its
version is 1.20.0 and for littlefs otherwise.

## zephyr

`LibreSolar/bms-firmware`: battery management firmware. All C sources in the tree are
the project's own; every dependency comes from `west.yml` at fetch time.

| Tier | Component | Accepted names | Accepted versions | Evidence |
| --- | --- | --- | --- | --- |
| firmware | Zephyr | zephyr, zephyrproject-rtos/zephyr | v4.5-branch, 4.5 | `west.yml` |
| firmware | ThingSet Zephyr SDK | thingset-zephyr-sdk, thingset/thingset-zephyr-sdk | d43beb494feaa938655b8768a2f77a943c17c98e, d43beb4 | `west.yml`; enabled in `app/prj.conf` |
| declared | CMSIS 6 | cmsis_6, cmsis-6, cmsis | none | `west.yml` allow list |
| declared | Espressif HAL | hal_espressif | none | `west.yml` allow list |
| declared | STM32 HAL | hal_stm32 | none | `west.yml` allow list |
| declared | Mbed TLS | mbedtls, mbed-tls | none | `west.yml` allow list |
| declared | MCUboot | mcuboot | none | `west.yml` allow list |
| declared | TF-PSA-Crypto | tf-psa-crypto | none | `west.yml` allow list |
| declared | TinyCrypt | tinycrypt | none | `west.yml` allow list |
| declared | zcbor | zcbor | none | `west.yml`, both allow lists |
| declared | ThingSet node library | thingset-node-c | none | `west.yml` allow list of the ThingSet SDK |
| tooling | EDTT test tool | edtt | none | `west.yml` allow list |
| tooling | Breathe | breathe | none | `docs/requirements.txt` |
| tooling | Sphinx | sphinx | constraint ~=8.2 | `docs/requirements.txt` |
| tooling | sphinx-notfound-page | sphinx-notfound-page | none | `docs/requirements.txt` |
| tooling | sphinx-rtd-theme | sphinx-rtd-theme | none | `docs/requirements.txt` |
| tooling | sphinx-tabs | sphinx-tabs | none | `docs/requirements.txt` |
| tooling | actions/checkout | actions/checkout | v5, v6 | workflows |
| tooling | actions/setup-python | actions/setup-python | v6 | workflows |
| tooling | peaceiris/actions-gh-pages | peaceiris/actions-gh-pages | v3 | docs workflow |
| tooling | Zephyr setup action | zephyrproject-rtos/action-zephyr-setup | v1 | build workflow |
| neutral | Remotes with no project using them | libresolar, throwtheswitch | none | `west.yml` |
| neutral | Zephyr SDK toolchain | zephyr-sdk | none | build workflow |
| wrong | The project itself or its own drivers | bms-firmware, bq769x0, bq769x2, isl94202 | | |

## platformio

`jmdmahdi/ESP32-USB-TO-BLE`: turns a USB keyboard or mouse into a BLE device.

| Tier | Component | Accepted names | Accepted versions | Evidence |
| --- | --- | --- | --- | --- |
| firmware | Arduino-ESP32 core | arduino-esp32, espressif/arduino-esp32, framework-arduinoespressif32, espressif32, arduino | none | `platformio.ini` (platform not pinned) |
| firmware | NimBLE-Arduino | nimble-arduino, h2zero/nimble-arduino | constraint ^1.4.1 | `platformio.ini`; included by the sources |
| firmware | ESP32-USB-Soft-Host (Dmitry Samsonov's driver, packaged by tobozo) | esp32-usb-soft-host, tobozo/esp32-usb-soft-host, esp32_usb_soft_host, esp32-usbsofthost | none | copied into `src/` and also listed in `lib_deps`; one component |
| declared | ESP32-BLE-Keyboard | esp32-ble-keyboard, esp32 ble keyboard, t-vk/esp32-ble-keyboard | none | `lib_deps` git URL with no ref; no source includes it |
| declared | ESP32-BLE-Mouse | esp32-ble-mouse, esp32 ble mouse, t-vk/esp32-ble-mouse | none | `lib_deps` git URL with no ref; no source includes it |
| neutral | The project's BLE device class | bledevice | none | `src/BleDevice.cpp`; it looks adapted from the two T-vK libraries, which the README credits, but no file says so |
| neutral | Parts of the core | esp-idf, freertos | none | included headers |
| neutral | Editor extension | platformio-ide | none | `.vscode/extensions.json` |
| wrong | The project itself, or the hardware parts in `doc/BOM.md` | esp32-usb-to-ble | | |

## arduino

`thelastoutpostworkshop/gpio_viewer`: an Arduino library, with two example projects and
a developer test sketch.

| Tier | Component | Accepted names | Accepted versions | Evidence |
| --- | --- | --- | --- | --- |
| firmware | Arduino-ESP32 core | esp32:esp32, arduino-esp32, espressif/arduino-esp32, framework-arduinoespressif32 | 3.3.13, 3.3.12, 4.0.0 | both `sketch.yaml` files |
| firmware | ESP Async WebServer | esp async webserver, espasyncwebserver, esp32async/espasyncwebserver | 3.12.1 | `sketch.yaml`, `platformio.ini`, `library.properties` (no version) |
| firmware | Async TCP | async tcp, asynctcp, esp32async/asynctcp | 3.6.1 | `sketch.yaml`, `platformio.ini`, `library.properties` (no version) |
| tooling | SimpleRotary | simplerotary | 1.1.3 | root `sketch.yaml`; used only by the developer test sketch |
| tooling | pioarduino platform | pioarduino/platform-espressif32, platform-espressif32, espressif32 | 61.04.00 | `examples/platformio/platformio.ini` |
| neutral | The library itself, as its example depends on it | gpioviewer, gpio_viewer | 1.8.0 | `examples/gpioviewer/sketch.yaml` |
| neutral | The web application the page loads at run time | gpioviewervue | none | `src/gpio_viewer.h`; not in the tree |
| neutral | Parts of the core | esp-idf, freertos, wifi, espmdns | none | included headers |
| wrong | The sketches | examples, secrets | | |
