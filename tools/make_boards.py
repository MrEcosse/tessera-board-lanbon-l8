"""Write the L8-HB, L8-HD and screen-only boards from the L8-HS's board.yaml at the top of this repository.

Every model shares the screen, touch, backlight and mood light; only the base differs. board.yaml holds that shared
part and, after the line "# ===== The base =====", the L8-HS's relays. This writes each other model's folder: the
shared part with its own base, and its tessera-board.yaml. Run it after changing board.yaml, from anywhere:

    python3 tools/make_boards.py          # write the folders
    python3 tools/make_boards.py --check  # say whether they are up to date
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MARK = '# ===== The base ====='

# The L8-HD's dimmer output joins the board's own output: list (a second output: block would be a duplicate key).
DIMMER_OUTPUT = '''
  # The L8-HD's dimmer: each level as a frame on the serial line to the module (the base below).
  - platform: template
    id: dimmer_level
    type: float
    write_action:
      - lambda: |-
          static bool started = false;
          if (!started) {
            // Wake the dimmer module once, as openHASP does.
            id(dimmer_line).write_array({0x20, 0x20, 0xEF, 0x01, 0x4D, 0xA3, 0x00, 0x00, 0x00, 0x00});
            started = true;
          }
          const uint8_t percent = (uint8_t) lroundf(state * 100.0f);
          id(dimmer_line).write_array({0xEF, 0x02, percent, (uint8_t) (0xED ^ percent)});
'''
OUTPUT_END = '''    id: output_blue
    pin: GPIO33
'''

TOP = '''# Written by tools/make_boards.py from the board.yaml at the top of this repository: change that one and run the
# tool, not this file. This is the {model}: {what}.
'''

BASES = {
    'l8-hb': ('L8-HB', 'the screen and its 16 A boiler relay', '''# The L8-HB's 16 A boiler relay as a switch in Home Assistant. It starts off after a power cut; RESTORE_DEFAULT_OFF in
# a screen's Override YAML (`!extend`) brings it back as it was instead.
switch:
  - platform: gpio
    id: boiler_relay
    name: Boiler
    pin: GPIO27
    restore_mode: ALWAYS_OFF
'''),
    'l8-hd': ('L8-HD', 'the screen and its dimmer', '''# The L8-HD's dimmer as a dimmable light in Home Assistant. The panel talks to the dimmer module in the base over a
# serial line on GPIO12 at 115200 baud, as openHASP does (src/sys/gpio/hasp_gpio.cpp, SERIAL_DIMMER_L8_HD): once at
# start 20 20 EF 01 4D A3 00 00 00 00, then for each level EF 02 <0 to 100> <ED xor level>. EU modules take the line
# inverted, AU and US ones not: DIMMER_REGION, asked in New screen. It starts off after a power cut. Its output,
# dimmer_level, is with the others under output: above.
uart:
  - id: dimmer_line
    baud_rate: 115200
    tx_pin:
      number: GPIO12
      inverted: ${ "true" if DIMMER_REGION == "EU" else "false" }
      ignore_strapping_warning: true   # MTDI: the line idles low at boot

light:
  - platform: monochromatic
    id: dimmer_light
    name: Light
    output: dimmer_level
    gamma_correct: 1.0
    default_transition_length: 0s
    restore_mode: ALWAYS_OFF
'''),
    'l8-screen': ('L8 screen only', 'the screen alone, for an L8-HT or a base this repository does not know', '''# Nothing from the base: the L8-HT's thermostat pins are not known yet (README.md, "The thermostat"). A screen's
# Override YAML can add what its base has.
'''),
}

DESCRIPTIONS = {
    'l8-hb': '''# The Lanbon L8-HB (boiler relay) as a Tessera board of your own (Tessera 0.4.135 or later). Written by
# tools/make_boards.py. README.md at the top of this repository says how to use it.
tessera_board: 1

id: lanbon-l8-hb
name: Lanbon
model: L8-HB
maker: MrEcosse
version: "{version}"
file: board.yaml

works:
  - The screen, touch, backlight, mood light and pictures, as on the L8-HS (tried there)
does_not_work:
  - "The energy counter: no support yet"
not_tested:
  - The boiler relay on GPIO27, on a real L8-HB
  - Units with the newer WS2811 mood light
''',
    'l8-hd': '''# The Lanbon L8-HD (dimmer) as a Tessera board of your own (Tessera 0.4.135 or later). Written by
# tools/make_boards.py. README.md at the top of this repository says how to use it.
tessera_board: 1

id: lanbon-l8-hd
name: Lanbon
model: L8-HD
maker: MrEcosse
version: "{version}"
file: board.yaml
choices:
  # EU (230 V) dimmer modules take the serial line inverted, AU and US (120 V) ones not.
  DIMMER_REGION: [EU, AU-US]

works:
  - The screen, touch, backlight, mood light and pictures, as on the L8-HS (tried there)
does_not_work:
  - "The energy counter: no support yet"
not_tested:
  - "The dimmer (openHASP's serial frames on GPIO12), on a real L8-HD"
  - Units with the newer WS2811 mood light
''',
    'l8-screen': '''# The Lanbon L8's screen alone as a Tessera board of your own (Tessera 0.4.135 or later), for an L8-HT or a base this
# repository does not know. Written by tools/make_boards.py. README.md at the top of this repository says how to use it.
tessera_board: 1

id: lanbon-l8-screen
name: Lanbon
model: L8 screen only
maker: MrEcosse
version: "{version}"
file: board.yaml

works:
  - The screen, touch, backlight, mood light and pictures, as on the L8-HS (tried there)
does_not_work:
  - "Nothing in the base: the L8-HT's thermostat and the energy counter have no support yet"
not_tested:
  - Units with the newer WS2811 mood light
''',
}


def version():
    for line in (ROOT / 'tessera-board.yaml').read_text().splitlines():
        if line.startswith('version:'):
            return line.split(':', 1)[1].strip().strip('"')
    raise SystemExit('tessera-board.yaml has no version')


def wanted():
    text = (ROOT / 'board.yaml').read_text()
    if text.count(MARK) != 1:
        raise SystemExit(f'board.yaml needs the line "{MARK}" once')
    shared = text.split(MARK)[0].rstrip('\n') + '\n'
    files = {}
    for folder, (model, what, base) in BASES.items():
        board = TOP.format(model=model, what=what) + shared + '\n' + MARK + '\n' + base
        if folder == 'l8-hd':
            board = board.replace('  ROTATION_LANDSCAPE: "90"\n',
                                  '  ROTATION_LANDSCAPE: "90"\n  # The dimmer module\'s region, asked in New screen (the base below).\n'
                                  '  DIMMER_REGION: "EU"\n', 1)
            if board.count(OUTPUT_END) != 1:
                raise SystemExit('board.yaml: the mood light\'s blue output is not where tools/make_boards.py looks')
            board = board.replace(OUTPUT_END, OUTPUT_END + DIMMER_OUTPUT, 1)
        files[ROOT / folder / 'board.yaml'] = board
        files[ROOT / folder / 'tessera-board.yaml'] = DESCRIPTIONS[folder].format(version=version())
    return files


def main():
    check = '--check' in sys.argv[1:]
    stale = []
    for path, text in wanted().items():
        if not path.exists() or path.read_text() != text:
            stale.append(path.relative_to(ROOT))
            if not check:
                path.parent.mkdir(exist_ok=True)
                path.write_text(text)
    if check and stale:
        raise SystemExit('Out of date, run tools/make_boards.py: ' + ', '.join(map(str, stale)))
    print('Written: ' + ', '.join(map(str, stale)) if stale and not check else 'Up to date.')


if __name__ == '__main__':
    main()
