# Lanbon L8 for Tessera

> [!NOTE]
> **Needs Tessera 0.4.135 or later**, the first version that can add a board it does not ship itself, by a link,
> under **New screen > I have another screen**. Tessera's own support for the L8 is also proposed in
> [pull request #634](https://github.com/MaxGramser/homeassistant_espscreen/pull/634), which builds on
> [#578](https://github.com/MaxGramser/homeassistant_espscreen/pull/578).

The **Lanbon L8** smart wall switch as a [Tessera](https://github.com/MaxGramser/homeassistant_espscreen) screen:
your Home Assistant tiles, pages, alerts and pictures on its 2.8-inch touch screen, with its relays and mood light still
working.

This is a community board: it is not made or tested by Tessera's developer. It is added to Tessera with a link, and
Tessera builds and updates it like its own boards.

<table>
  <tr>
    <td width="50%"><img src="images/l8-office.jpg" alt="An L8 on the wall with a Tessera page for an office: lights, a desk lamp, two switches and an all-off button"></td>
    <td width="50%"><img src="images/l8-thermostat.jpg" alt="An L8 showing a thermostat card with the set temperature, plus and minus keys, heat and auto modes, and a boiler switch"></td>
  </tr>
  <tr>
    <td align="center">A room's lights and switches, two columns standing up</td>
    <td align="center">A thermostat with a boiler switch below</td>
  </tr>
  <tr>
    <td width="50%"><img src="images/l8-music.jpg" alt="An L8 showing a media player card with the track, its progress, play and skip keys and a volume slider"></td>
    <td width="50%"><img src="images/l8-energy-flow.jpg" alt="An L8 showing the energy flow between solar, the grid, a home battery and the house, with two immersion heaters below"></td>
  </tr>
  <tr>
    <td align="center">Music, with its controls (album covers show too, with Tessera 0.4.135 or newer)</td>
    <td align="center">The home's energy flow</td>
  </tr>
  <tr>
    <td width="50%"><img src="images/l8-weather.jpg" alt="An L8 showing a weather card with the next days and a temperature and rain chart"></td>
    <td width="50%"><img src="images/l8-cameras.jpg" alt="An L8 showing a Cameras page with two live camera pictures, Front Door and Side Door"></td>
  </tr>
  <tr>
    <td align="center">The weather and its forecast</td>
    <td align="center">Two cameras on one page (photographed in a dark room, so the phone made it look blue)</td>
  </tr>
  <tr>
    <td width="50%"><img src="images/l8-weather-clock.jpg" alt="An L8 in standby showing the weather clock: the time, the date and the temperature over a sunny sky"></td>
    <td width="50%"></td>
  </tr>
  <tr>
    <td align="center">Standby with the weather clock (it draws on the switch, not in the editor's preview)</td>
    <td></td>
  </tr>
</table>

## Which L8 this is for

This board is for the **original L8**, sold from about 2020: a front panel with an **ESP32-WROVER-B** module and a
12-pin header on its back, on PCB revisions V1.14 to V1.17, in the L8-HS (three relays), L8-HD, L8-HB and L8-HT models
below.

Lanbon's current L8 range on its own website shares the name and the 2.8-inch screen, but has other models (a 7-in-1
L8-HS, an L8-HS4, an L8-HF fan switch), Tuya editions, and no published hardware details, so it may not be the same
inside. Before you buy one for Tessera, or flash one you have, take the panel off its base and check for the
ESP32-WROVER-B module and the header. If yours is from the newer range and you have looked inside, please open an
issue with photos.

## What it is

The original L8 is a mains wall switch in a 86 x 86 mm (EU) or 120 x 74 mm (US) frame, with a 240 x 320 touch screen (ST7789V,
FT6336U capacitive touch), an ESP32-WROVER-B with 8 MB of flash and 8 MB of PSRAM, a dimmable backlight, an RGB mood
light along the bottom and, depending on the model:

| Model | What it switches | Board here | Tried |
| --- | --- | --- | --- |
| L8-HS | three relays | the top of this repository | yes |
| L8-HB | one 16 A relay, for a boiler | [l8-hb/](l8-hb/) | not yet |
| L8-HD | a dimmer | [l8-hd/](l8-hd/) | not yet |
| L8-HT | a thermostat (floor heating, 16 A) | [l8-screen/](l8-screen/), the screen alone (help wanted, below) | screen only |

The screen, the touch and the mood light are the same on all of them, so each model is a board of its own with its
base always there: nothing to add afterwards.

## What works

Tried on two three-relay L8-HS switches:

- the picture, standing up (how the switch hangs) and lying down, with the right colours;
- touch across the whole glass, to the very edges, and swiping between pages;
- the backlight: dimming, standby and fully dark;
- the mood light, as a light in Home Assistant;
- the three relays, as switches in Home Assistant (below);
- pictures: album covers on the media card and live camera pictures;
- the extras its 8 MB of flash allows, such as the energy flow, the weather chart and the clock faces for standby.

Not tried yet: the L8-HD, L8-HB and L8-HT, and units with the newer WS2811 mood light. Tried one of these? Please open
an issue and say how it went.

## Add the board to Tessera

You need Tessera 0.4.135 or later: in Home Assistant, update the Tessera app first.

1. In Tessera, open **New screen**, choose **I have another screen**, then **Add a board with a link or a folder**.
2. Paste the link for your model:

   | Model | Link |
   | --- | --- |
   | L8-HS | `https://github.com/MrEcosse/tessera-board-lanbon-l8` |
   | L8-HB | `https://github.com/MrEcosse/tessera-board-lanbon-l8/tree/main/l8-hb` |
   | L8-HD | `https://github.com/MrEcosse/tessera-board-lanbon-l8/tree/main/l8-hd` |
   | L8-HT, or a base not listed | `https://github.com/MrEcosse/tessera-board-lanbon-l8/tree/main/l8-screen` |

3. Tessera shows what the board is, what works and what has not been tried. Add it. Add more than one if you have
   several models.

**Lanbon L8-HS** (or your model) is now in New screen's list. Tessera always uses this repository's newest release and remembers which one
each screen was built from, so a later change here never alters a screen until you choose to update it.

## Install it on a switch

The first install goes over the pins behind the screen, with a USB-to-serial adapter, once per switch: see
**[FLASHING.md](FLASHING.md)**. After that, every update goes over Wi-Fi from Tessera.

In short:

1. Mains off, panel off its base.
2. In New screen, choose your Lanbon L8 model (an L8-HD also asks EU or AU-US), name it, pick **standing up**, and at the cable step choose
   **Rather do it yourself? Download the file**.
3. Wire the adapter to the header, hold IO0 on GND at power-up, erase the flash and write the file.
4. Take IO0 off GND, power it up, and it joins your Wi-Fi and Home Assistant.
5. Then build or import its pages. The relays or the dimmer are there already.

## Relays and the dimmer

Each model's board has its base built in, from the first install:

| Model | In Home Assistant |
| --- | --- |
| L8-HS | Relay 1, Relay 2 and Relay 3 (K1 to K3: GPIO12, 14 and 27) |
| L8-HB | Boiler (GPIO27) |
| L8-HD | Light, dimmable |
| L8-HT | nothing yet (below) |

They are entities of the screen in Home Assistant, and a tile on the screen controls them like any other. They start
off after a power cut; to bring one back as it was, put this in the screen's **Override YAML** (with the id `relay_2`,
`relay_3`, `boiler_relay`, or for the dimmer `light:` and `dimmer_light`):

```yaml
switch:
  - id: !extend relay_1
    restore_mode: RESTORE_DEFAULT_OFF
```

**The dimmer.** The panel drives the dimmer module in the base over a serial line on GPIO12 at 115200 baud, with the
frames openHASP uses. EU and AU/US modules differ: on EU ones the line is inverted, so New screen asks which you have.
If the light does not respond, the other answer is the one to try.

**Installing an override change.** Saving an Override YAML in Tessera does not offer an update: Tessera shows **Update
firmware** only when a newer firmware is out, and the screen's **Settings** offers **Update the board** only when
this repository has a newer release. But any build of the screen takes its override along, and adding an icon is one:

1. Save the Override YAML (**Save & check**).
2. On the screen's **Icons** page, add an icon it does not carry yet. Tessera offers to build and install the screen,
   over Wi-Fi, with the override in it. (Adding a plugin does the same.)

Keep the icon or take it off again later; either way the override stays. Without Tessera, the switch can also be built
on your own computer: **Download screen files** in the screen's menu, then, in that folder, with
[uv](https://docs.astral.sh/uv/) installed,
`uvx --python 3.13 --from esphome==2026.11.1 esphome run <name>.yaml --device <the switch's IP address>`.

**The thermostat (L8-HT): help wanted.** Nobody has published which pins the L8-HT's relay and floor-temperature probe
use, and openHASP lists it as not tested either. If you have one and would like to help:

1. Back up its factory firmware first (FLASHING.md, step 3).
2. With the panel off its base and powered from your adapter's 5 V, still on its factory firmware, put an LED with a
   1 kΩ resistor between each of the K1, K2 and K3 pins and GND in turn, and switch the heating on and off in
   Lanbon's app. The pin whose LED follows is the relay.
3. Open an issue with what you found, a photo of both sides of the panel and the base, and the PCB version.

With that, a board for the L8-HT can follow. Until then, [l8-screen/](l8-screen/) runs its screen.

## The editor's preview

Tessera's editor draws its preview with ready-made builds of the firmware, one for each size and look of screen it
ships. For a compact screen like the L8 it has only the builds of the small 4 MB boards, which leave out some of what
the L8's 8 MB of flash allows, so the preview of an L8 lacks them: of the clock faces, only the classic one draws in
the preview. The switch itself has them all: the weather clock, for one, shows on the switch but not in the preview. Check
a choice on the switch rather than in the preview. This goes away if the L8 is built into Tessera (pull request
#634).

## Layout

Standing up, a page holds one column of four tiles, each about 39 x 10 mm. Two columns of four (each about 19 x 10 mm)
also work: choose them in Tessera's editor, beside the pages, without a new build. Two columns suit buttons, switches
and scenes. A tile two cells wide is too narrow there for a thermostat's arrows or a slider, so give those one cell.
Lying down, a page holds two columns of three.

## Mood light

Most units drive the mood light with three PWM pins (red GPIO26, green GPIO32, blue GPIO33), which is what this board
does: it appears in Home Assistant as the screen's **LED** light. Its colour is not even along the strip; that is the
hardware. Newer units have a strip of WS2811 LEDs on GPIO26 instead, which this board does not drive yet.

## Pins

| Part | Pins |
| --- | --- |
| Display SPI | CLK GPIO19, MOSI GPIO23, MISO GPIO25 |
| Display (ST7789V) | CS GPIO22, DC GPIO21, reset GPIO18 |
| Touch (FT6336U) | SDA GPIO4, SCL GPIO0, no interrupt or reset line |
| Backlight | GPIO5 |
| Mood light | GPIO26, GPIO32, GPIO33 |
| Relays | GPIO12, GPIO14, GPIO27 (by model) |
| Energy pulses (some units) | GPIO35 (not used yet) |

PCB V1.17 also has a Tuya chip beside the ESP32; Tessera leaves it alone.

## The files

| File | What |
| --- | --- |
| `tessera-board.yaml` | what the board is and how far it has been tried, as Tessera shows it |
| `board.yaml` | the L8-HS: display, touch, memory, backlight, mood light, sizes and its three relays |
| `l8-hb/`, `l8-hd/`, `l8-screen/` | the other models, the same two files each, written from `board.yaml` |
| `tools/make_boards.py` | writes those folders; run it after changing `board.yaml` |
| `photo.jpg`, `CHANGELOG.md` | for Tessera's Boards page: the L8-HS on the wall, and what changed in each version |
| `FLASHING.md` | the first install, step by step |

## Thanks

- [wiktorschmidt](https://github.com/wiktorschmidt), who brought the L8 to Tessera first in
  [pull request #578](https://github.com/MaxGramser/homeassistant_espscreen/pull/578). The touch calibration, the
  header pinout, the backup step and several pin notes in this board and its guide are his.
- [MaxGramser](https://github.com/MaxGramser) and the [Tessera](https://github.com/MaxGramser/homeassistant_espscreen)
  project.
- The [openHASP](https://github.com/HASwitchPlate/openHASP) and ESPHome communities, whose pin tables and dimmer
  protocol made this possible.

## Licence

AGPL-3.0, as Tessera, whose board files this one follows.
