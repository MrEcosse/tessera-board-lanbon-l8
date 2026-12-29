# Flashing a Lanbon L8 for the first time

The L8 has no USB port, so the first install goes over a USB-to-serial adapter on the pins between the screen and its
mains base. You do this once per switch. After that, Tessera updates the switch over Wi-Fi like any other screen.

Allow about 20 minutes for the first one, mostly for the firmware build. The next switches take a few minutes each.

## Safety first

The L8 runs on mains electricity (110 to 240 V).

- **Switch the circuit off at the consumer unit** before you take a switch off the wall.
- Flash the **front panel only**, off its base. The panel unclips from the base. It is powered by your adapter while
  you flash it, never by the mains.
- Never connect a USB adapter to a panel that sits on a live base.

If you are not comfortable working on a wall switch, ask an electrician to take the panels off and put them back.

## Is it the right L8?

This guide is for the original L8, with an ESP32-WROVER-B module on the back of the front panel and the 12-pin
header described below. Lanbon's current L8 range may differ inside (README.md, "Which L8 this is for"). If your panel
has neither, stop here.

## What you need

- A **USB-to-serial adapter with 3.3 V signals** (CH340, CP2102 or FTDI). Many have a jumper or switch for 3.3 V or
  5 V; set it to **3.3 V**. The ESP32's pins are 3.3 V only. The adapter must also have a 5 V pin that can power the
  panel (most do).
- **Thin solid-core wire.** The strands of an old Ethernet cable are ideal. The header's holes are too small for
  Dupont jumper wires, but bare solid-core wire pushed in holds well enough without soldering.
- On Windows, the adapter's driver (for a CH340: WCH's CH341SER). Device Manager shows the adapter under
  **Ports (COM & LPT)** as a COM port when it works.
- A Tessera app of version 0.4.135 or later, with this board added (README.md, "Add the board to Tessera").

## 1. The header

On the back of the panel is a 12-pin header, two rows of six, labelled on the board. On PCB V1.15:

| Pin | Top row | Bottom row |
| --- | --- | --- |
| 1 | GND | K1 |
| 2 | K2 | BP |
| 3 | K3 | HUMI |
| 4 | 5V | 3V3 |
| 5 | TX | CF |
| 6 | RX | IO0 |

Check the labels on your own board: a different revision may differ.

Wire it like this:

| Adapter | Panel |
| --- | --- |
| GND | GND |
| 5V | 5V |
| TX | RX |
| RX | TX |
| GND (a second wire, or a jumper) | IO0, to start in flash mode |

TX goes to RX and RX to TX: each side's "send" goes to the other's "receive". If you get nothing at all later, swap
these two first.

## 2. Flash mode

The L8 has no reset button. Flash mode is chosen at the moment it powers up:

1. Connect **IO0 to GND**.
2. Then plug the adapter into the computer, which powers the panel up.
3. The screen stays **dark**. If anything appears on it (Lanbon's own screens as it came out of the box, or another
   firmware such as openHASP or ESPHome), IO0 was not on GND at power-up: unplug, check the wire and try again.

The panel stays in flash mode until it loses power. **Before each command below, put it back into flash mode** by
unplugging the adapter and plugging it in again with IO0 still on GND.

## 3. Back up what is on it (optional, recommended)

This is the one step ESPHome Web cannot do, so it needs the command line.

To be able to go back to what is on the switch now (Lanbon's own firmware as it came out of the box, or whatever you
put on it since, such as openHASP), read the whole flash first. It takes a few minutes.
This uses `esptool`, run through `uv` (on Windows, install `uv` once from https://docs.astral.sh/uv/; then open a new
command window):

```
uvx --from esptool esptool --port COM5 --baud 115200 --before no_reset read-flash 0 0x800000 l8-backup.bin
```

Use your adapter's port: `COM5` on Windows, something like `/dev/ttyUSB0` on Linux or `/dev/cu.usbserial-...` on a
Mac. `--before no_reset` stops esptool trying to reset the chip itself, which a plain adapter cannot do. Keep one
backup per switch, named after its room.

## 4. Get the firmware from Tessera

1. In Tessera, open **New screen**, choose **I have another screen**, then **Lanbon L8**.
2. Give it its name and room, and pick **standing up** when it asks how it will hang.
3. At the cable step, choose **Rather do it yourself? Download the file**.
4. Tessera builds the firmware with its own ESPHome and offers a `.factory.bin` file. Save it.

Build it with Tessera, not with your own copy of ESPHome: Tessera only builds with the ESPHome month its app uses, and
refuses a newer one. Tessera's build also writes the screen's profile into Home Assistant's ESPHome folder, so it can
update the switch later.

## 5. Write it

The easiest way is **ESPHome Web**, in Chrome or Edge on the computer the adapter is plugged into:

1. Put the panel into flash mode (step 2).
2. Open https://web.esphome.io and click **Connect**. Choose the adapter's port.
3. Click **Install**, choose the `.factory.bin` file from step 4, and tick **Erase device** when it offers it.
4. Wait until it says the installation is done. It may offer to reset the device: it cannot, as the adapter has no
   reset line, so that is step 6.

Erasing matters: it clears the settings and the layout of the flash of whatever ran before, Lanbon's own firmware or
another one.

If Tessera's own New screen offers to install **In this computer** for this board, that is worth trying first, with the
panel in flash mode and the adapter's port: it writes the same file from the browser without a download.

**If ESPHome Web fails partway.** Browsers write at a high speed, which loose wires do not always manage. The command
line can write slowly. Put the panel into flash mode before each of these two commands:

```
uvx --from esptool esptool --port COM5 --baud 115200 --before no_reset erase-flash
uvx --from esptool esptool --port COM5 --baud 115200 --before no_reset write-flash 0x0 hallway.factory.bin
```

with your own port and file name.

## 6. First start

1. Take **IO0 off GND**.
2. Unplug the adapter and plug it in again. The screen lights up and joins your Wi-Fi.
3. Tessera's New screen page follows it, and Home Assistant adds it.

Before you put the panel back on its base, unplug the adapter. Then switch the mains back on.

If the switch was in Home Assistant before (through Lanbon's own app, openHASP, ESPHome or a test device of the same
name), delete that old device first, so the new one can take its place.

## After the first start: layout and relays

Tessera opens a screen's layout and its **Override YAML** only once the screen has joined, so these come after the
first start, not before:

1. **Pages.** In Tessera, open the new screen and build its pages, or bring them from elsewhere: **More > Copy layout
   from...** another screen, or **More > Import layout...** a layout you exported earlier (from a screen you are
   replacing, say: export it before you remove that screen).
2. **Relays.** Paste your model's file from [overrides/](overrides/) into **More > Override YAML** (README.md,
   "Relays and the dimmer"), then press the screen's **Update**. That update goes over Wi-Fi: no more cables.

## Moving a switch that already ran Tessera

Home Assistant knows an ESPHome device by its MAC address, which stays with the switch whatever it runs. If the switch
was already in Home Assistant, as a test device or an earlier Tessera screen, remove those first, or Home Assistant
keeps talking to it with the old key ("password not accepted") and cannot add the new screen:

1. In Tessera, **Export layout** from the old screen if you want its pages, then **Remove screen**.
2. In Home Assistant, **Settings > Devices & services > ESPHome**: delete any entry left for the switch.
3. Then New screen and the flash above. Keep the new screen in Tessera afterwards: its keys live in its profile,
   and removing it means flashing over the header again.

## When it goes wrong

| What you see | What it means |
| --- | --- |
| No COM port appears | A driver missing (Device Manager shows a device with a yellow warning under Other devices), or a USB cable that only charges. |
| `Failed to connect` or `Possible serial noise or corruption` | The panel is not in flash mode: it booted normally and its chatter on the line looks like noise. Repeat step 2. Also check the adapter is at 3.3 V and GND is wired. |
| It connects, then stops partway | A loose wire or too little current from the adapter's 5 V. Shorten the wires, try another USB port, keep `--baud 115200`. |
| The screen stays dark after writing | IO0 still on GND. Take it off and power the panel up again. |
| Tessera says "Waiting for the screen" | Home Assistant has not allowed the switch to perform actions: Settings > Devices & services > ESPHome, the switch's settings, **Allow the device to perform Home Assistant actions**. |
| An update over Wi-Fi is refused as too large | The switch had a plain ESPHome install before, built for 4 MB of flash. Flash it once over the header as above. |
| A warning like `BAD_INDICATOR` in the log | Something without the switch's key tried to talk to it, usually an old ESPHome dashboard entry. Harmless. |

The warnings about `lv_obj_add_flag` being deprecated during a build are harmless too. A build that fails shows a line
with `error:` higher up in its log.
