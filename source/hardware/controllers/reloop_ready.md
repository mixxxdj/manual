(reloop-ready)=

# Reloop Ready

:::{sectionauthor} Nikolaus Einhauser <nikolaus.einhauser@mixxx.org>
:::

The Reloop Ready controller is an entry-level 2-Deck {term}`MIDI` controller
featuring a built-in 4-channel USB audio interface.

- [Manufacturer’s product page](https://www.reloop.com/reloop-ready)
- [Serato DJ Hardware Page](https://serato.com/dj/hardware/reloop-ready)
- [Instruction Manual](https://www.reloop.com/media/catalog/product/pdf/2/4/3/243598_Reloop_IM.pdf)

% - [Mapping Forum Thread]() TODO

:::{versionadded} 2.6.0
:::

## Audio Setup

For the controllers internal Audio interface to interact properly with Mixxx,
the following channel assignments are required:

| Output Channels | Assigned to |
| --- | --- |
| 1-2 | Main |
| 3-4 | Headphones |

```{figure} ../../_static/controllers/reloop_ready_front.svg
   :align: center
   :width: 100%
   :figwidth: 100%
   :alt: Reloop-Ready (schematic view)
   :figclass: pretty-figures

   Reloop-Ready (schematic view)
```

| No. | Control | Function |
| --- | --- | --- |
| 1 & 2 | {hwlabel}`GAIN`, {hwlabel}`HIGH`, {hwlabel}`LOW` | Gain / EQ. Which control each knob adjusts depends on the {ref}`Channel Knobs Assignment <reloop-ready-settings>` setting (default: {hwlabel}`HIGH` = High EQ, {hwlabel}`LOW` = Low EQ, {hwlabel}`GAIN` = Gain) |
| 3 | {hwlabel}`BROWSE` Encoder | Navigate the library view up and down |
| 3 | {hwlabel}`BROWSE` Encoder Button | See {mixxx:coref}`[Library],GoToItem` |
| 3 | {hwlabel}`SHIFT` + {hwlabel}`BROWSE` Encoder | Move the library focus horizontally |
| 3 | {hwlabel}`SHIFT` + {hwlabel}`BROWSE` Encoder Button | (Un-)maximize the library |
| 4 | {hwlabel}`LOAD` Button | Load the selected track onto the corresponding deck |
| 4 | {hwlabel}`SHIFT` + {hwlabel}`LOAD` Button | Unload the currently loaded track from the deck |
| 5 | {hwlabel}`FILTER` Knob | QuickEffect superknob (filter by default, can be changed in the UI or the preferences). With the "Low, Mid, High, Gain" {ref}`Channel Knobs Assignment <reloop-ready-settings>` this knob adjusts the Low EQ instead. |
| 6 | {hwlabel}`CUE` Button | Enable Deck output to headphone ({term}`PFL`) |
| 7 | {hwlabel}`SHIFT` Button | Access alternative functionality of some buttons. |
| 8 | {hwlabel}`TEMPO` Fader | Adjust the tempo of the Deck (direction can be changed in the Deck preferences). If the center notch does not match the neutral tempo, see the {ref}`Tempo Fader neutral correction <reloop-ready-settings>` setting. |
| 9 | Channel faders | Adjust the output level for each channel. |
| 10 | Crossfader | Fades between left and right deck. (make sure the orientation is set correctly in Mixxx) |
| 11 | Jog Wheel (vinyl mode on) | Touching the top of the platter stops playback, turning it scratches |
| 11 | Jog Wheel (vinyl mode off) | Temporarily bend the tempo (nudge) |
| 11 | {hwlabel}`SHIFT` + Jog Wheel (vinyl mode on) | Scratch at a third of the speed for finer adjustments |
| 12 | Pads | See {ref}`reloop-ready-pads` |
| 13 | {hwlabel}`VINYL` Button | Toggle vinyl mode of the jog wheel (see above) |
| 13 | {hwlabel}`SHIFT` + {hwlabel}`VINYL` Button | Toggle Slip Mode |
| 14 | {hwlabel}`KEY LOCK` Button | Toggle {term}`key lock` |
| 14 | {hwlabel}`SHIFT` + {hwlabel}`KEY LOCK` Button | Change Deck {term}`key` to match the other deck |
| 15 | {hwlabel}`PARAMETER 1/2` Buttons | See {ref}`reloop-ready-pads` |
| 16 | {hwlabel}`LOOP` Encoder | Halve / double the loop size |
| 16 | {hwlabel}`LOOP` Button | Set and enable a loop at the current play position |
| 16 | {hwlabel}`SHIFT` + {hwlabel}`LOOP` Button | Tap tempo to adjust the playback speed (default). Can be changed with the {ref}`SHIFT + Loop button action <reloop-ready-settings>` setting. |
| 17 | {hwlabel}`FX` Buttons | Toggle the corresponding effect of the effect unit (left deck: Effect Unit 1, right deck: Effect Unit 2) |
| 17 | {hwlabel}`SHIFT` + {hwlabel}`FX` Buttons | Load the next effect into the corresponding effect slot |
| 18 | {hwlabel}`LEVEL` | Effect unit super knob |
| 19 | {hwlabel}`MODE` | See {ref}`reloop-ready-pads` |
| 20 | {hwlabel}`SYNC` Button (short press) | Copy the Tempo from the other deck to this deck |
| 20 | {hwlabel}`SYNC` Button (long press) | Make this deck a tempo follower |
| 20 | {hwlabel}`SHIFT` + {hwlabel}`SYNC` Button | Toggle {term}`quantization` |
| 21 | {hwlabel}`CUE` Button | Cue Button |
| 22 | {hwlabel}`PLAY` Button | Play Button |
| 22 | {hwlabel}`SHIFT` + {hwlabel}`PLAY` Button | Censor (play in reverse then jump to where the track would've been) |

```{figure} ../../_static/controllers/reloop_ready_right.svg
   :align: center
   :width: 100%
   :figwidth: 100%
   :alt: Reloop-Ready Right side (schematic view)
   :figclass: pretty-figures

   Reloop-Ready (schematic view)
```

| No. | Control | Function |
| --- | --- | --- |
| 23 | {hwlabel}`Master Out` | [RCA Jack](https://en.wikipedia.org/wiki/RCA_connector) Outputting the {term}`main output` at line Level. Connect this to your speaker/amplifier. |
| 24 | {hwlabel}`Master Vol` | Output {term}`volume` of the {term}`main output`. |
| 25 | {hwlabel}`Cue Mix` | Ratio between {term}`main output` and cue/pfl signal. See {term}`cueing` and {term}`PFL`. |
| 26 | {hwlabel}`Cue Vol` | Volume of the {term}`PFL` signal (to your headphones). |
| 27 | {hwlabel}`🎧` | 3.5mm (1/8") [Phone Jack](https://en.wikipedia.org/wiki/Phone_connector_(audio)) outputting the {term}`PFL` signal. |

```{figure} ../../_static/controllers/reloop_ready_left.svg
   :align: center
   :width: 100%
   :figwidth: 100%
   :alt: Reloop-Ready Left side (schematic view)
   :figclass: pretty-figures

   Reloop-Ready (schematic view)
```

| No. | Control | Function |
| --- | --- | --- |
| 28 | {hwlabel}`iOS` USB-A Port | Used for connecting the Reloop Ready for DJ mobile-device DJ software (such as Algoriddim DJay Pro). See manufacturer manual. |
| 29 | {hwlabel}`PC iOS` Switch | Specify controller Mode. Needs to be set to {hwlabel}`PC` for usage with Mixxx! |
| 30 | {hwlabel}`PC/Power` USB-B Port | USB Port used for connecting the device to a laptop (and power in iOS mode). |
| 31 | {hwlabel}`🔒` | [Kensington Lock](https://en.wikipedia.org/wiki/Kensington_Security_Slot) |

(reloop-ready-pads)=

### Pad Section

```{figure} ../../_static/controllers/reloop_ready_pads.svg
   :align: center
   :width: 65%
   :figwidth: 100%
   :alt: Reloop Ready Pads
   :figclass: pretty-figures
```

The Reloop Ready features 8 RGB Pads. Their respective assignment can be changed by holding down the {hwlabel}`MODE` button and then pressing one of the respective Pad.
The Mode being accessed is printed below each pad.
Most modes use the two parameter buttons (left and right) below the pads. Pressed on their own they act as {hwlabel}`PARAMETER 1`, together with {hwlabel}`SHIFT` as {hwlabel}`PARAMETER 2`.
Unless a mode lists {hwlabel}`PARAMETER 2` separately, it does the same as {hwlabel}`PARAMETER 1`. If the {ref}`Button backlight <reloop-ready-settings>` setting is "Dim / Bright", those buttons will be dimly lit if they
have a function and fully off if they don't. With the other settings, there is no visual indication.

```{figure} ../../_static/controllers/reloop_ready_pads_labelled.svg
   :align: center
   :width: 65%
   :figwidth: 100%
   :alt: Reloop Ready Pads
   :figclass: pretty-figures
```

#### Hotcue Mode

```{figure} ../../_static/controllers/reloop_ready_pads_hotcue.svg
   :align: center
   :width: 65%
   :figwidth: 100%
   :alt: Reloop Ready Pads in Hotcue Mode (first page)
   :figclass: pretty-figures

   Hotcue Mode (first page)
```

```{figure} ../../_static/controllers/reloop_ready_pads_hotcue_shift.svg
   :align: center
   :width: 65%
   :figwidth: 100%
   :alt: Reloop Ready Pads in Hotcue Mode with SHIFT held
   :figclass: pretty-figures

   Hotcue Mode with {hwlabel}`SHIFT` held
```

| No. | Control | Function |
| --- | --- | --- |
| 1 - 8 | Hotcue Pad (unlit) | Create {term}`hotcue` at the current playposition |
| 1 - 8 | Hotcue Pad (lit and track playing) | Jump to hotcue position and continue playing |
| 1 - 8 | Hotcue Pad (lit and track stopped) | Jump to hotcue position and play until pad is released |
| 1 - 8 | {hwlabel}`SHIFT` + Hotcue Pad | Delete corresponding hotcue |
| 9 | {hwlabel}`PARAMETER 1` left | Switch the pads to the previous page of 8 hotcues (1 - 8 → 25 - 32 → 17 - 24 → 9 - 16 → 1 - 8) |
| 9 | {hwlabel}`PARAMETER 1` right | Switch the pads to the next page of 8 hotcues (1 - 8 → 9 - 16 → 17 - 24 → 25 - 32 → 1 - 8) |
| 9 | {hwlabel}`PARAMETER 2` left | Change the focused (most recently used) hotcue to the previous color of the {ref}`hotcue color palette <configuration-colors-palette>` |
| 9 | {hwlabel}`PARAMETER 2` right | Change the focused (most recently used) hotcue to the next color of the {ref}`hotcue color palette <configuration-colors-palette>` |

#### Auto Loop Mode

```{figure} ../../_static/controllers/reloop_ready_pads_auto_loop.svg
   :align: center
   :width: 65%
   :figwidth: 100%
   :alt: Reloop Ready Pads in Auto Loop Mode (default loop sizes)
   :figclass: pretty-figures

   Auto Loop Mode (default loop sizes)
```

| No. | Control | Function |
| --- | --- | --- |
| 1 - 8 | Red Auto Loop Pad | If no pad is lit, create a loop of the pad's size at the current playposition. Pressing an unlit pad while a loop is already active resizes that loop. Pressing a lit pad deactivates the loop. The size of the first pad is set by the {ref}`loop size setting <reloop-ready-settings>`, each following pad doubles it. |
| 9 | {hwlabel}`PARAMETER 1` left | Halve the loop size of each pad |
| 9 | {hwlabel}`PARAMETER 1` right | Double the loop size of each pad |

#### Manual Loop Mode

```{figure} ../../_static/controllers/reloop_ready_pads_manual_loop.svg
   :align: center
   :width: 65%
   :figwidth: 100%
   :alt: Reloop Ready Pads in Manual Loop Mode
   :figclass: pretty-figures

   Manual Loop Mode
```

```{figure} ../../_static/controllers/reloop_ready_pads_manual_loop_shift.svg
   :align: center
   :width: 65%
   :figwidth: 100%
   :alt: Reloop Ready Pads in Manual Loop Mode with SHIFT held
   :figclass: pretty-figures

   Manual Loop Mode with {hwlabel}`SHIFT` held
```

| No. | Control | Function |
| --- | --- | --- |
| 1 | Blue Pad | Set Loop In position at current playposition |
| 2 | Blue Pad | Set Loop Out position at current playposition |
| 3 | Red Pad | Toggle the current loop on/off (reactivating a loop seeks back to it if the playposition is behind it) |
| 4 | Red Pad | Seek to Loop In point |
| 5 | Green Pad | Halve size of currently active loop |
| 6 | Green Pad | Double size of currently active loop |
| 7 | Cyan Pad | Move Loop backwards by some beats (default: 4 beats) |
| 7 | {hwlabel}`SHIFT` + Cyan Pad | Move Loop backwards by the current loopsize |
| 8 | Cyan Pad | Move Loop forwards by some beats (default: 4 beats) |
| 8 | {hwlabel}`SHIFT` + Cyan Pad | Move Loop forwards by the current loopsize |
| 9 | {hwlabel}`PARAMETER 1` left | Halve the size moved by the Cyan Pads |
| 9 | {hwlabel}`PARAMETER 1` right | Double the size moved by the Cyan Pads |

#### Sampler Mode

```{figure} ../../_static/controllers/reloop_ready_pads_sampler.svg
   :align: center
   :width: 65%
   :figwidth: 100%
   :alt: Reloop Ready Pads in Sampler Mode (first bank)
   :figclass: pretty-figures

   Sampler Mode (first bank)
```

```{figure} ../../_static/controllers/reloop_ready_pads_sampler_shift.svg
   :align: center
   :width: 65%
   :figwidth: 100%
   :alt: Reloop Ready Pads in Sampler Mode with SHIFT held
   :figclass: pretty-figures

   Sampler Mode with {hwlabel}`SHIFT` held
```

The pads control a bank of 8 samplers (samplers 1 - 8 by default). Each deck selects its bank independently.

| No. | Control | Function |
| --- | --- | --- |
| 1 - 8 | Sampler Pad (unlit) | Load currently selected track into corresponding sampler |
| 1 - 8 | Sampler Pad (lit white) | Play sample from the {term}`cue` |
| 1 - 8 | {hwlabel}`SHIFT` + Sampler Pad (sample playing) | Stop sample |
| 1 - 8 | {hwlabel}`SHIFT` + Sampler Pad (sample stopped) | Unload/eject sample |
| 9 | {hwlabel}`PARAMETER 1` left | Switch to the previous bank of 8 samplers (wraps around to the last full bank) |
| 9 | {hwlabel}`PARAMETER 1` right | Switch to the next bank of 8 samplers (e.g. 1 - 8 → 9 - 16; wraps around after the last full bank) |

#### Pitch Play Mode

```{figure} ../../_static/controllers/reloop_ready_pads_pitch_play.svg
   :align: center
   :width: 65%
   :figwidth: 100%
   :alt: Reloop Ready Pads in Pitch Play Mode (middle range, default)
   :figclass: pretty-figures

   Pitch Play Mode (middle range, default)
```

```{figure} ../../_static/controllers/reloop_ready_pads_pitch_play_shift.svg
   :align: center
   :width: 65%
   :figwidth: 100%
   :alt: Reloop Ready Pads in Pitch Play Mode with SHIFT held
   :figclass: pretty-figures

   Pitch Play Mode with {hwlabel}`SHIFT` held
```

Each pad plays the selected {term}`hotcue` (hotcue 1 by default) with the {term}`key` shifted by a number of semitones.
The pads cover one of three ranges. The pad that plays the hotcue in its original key is lit white.

| Range | Top row (pads 1 - 4) | Bottom row (pads 5 - 8) | White pad |
| --- | --- | --- | --- |
| Up | +5 … +8 | 0 … +3 | 5 |
| Middle | 0 … +3 | -4 … -1 | 1 |
| Down | -3 … 0 | -7 … -4 | 4 |

| No. | Control | Function |
| --- | --- | --- |
| 1 - 8 | Purple Pad | Shift the key by the pad's amount and play the selected hotcue (created at the current playposition if it doesn't exist yet). The key stays shifted after releasing the pad. |
| 1 - 8 | {hwlabel}`SHIFT` + Pad | Select which hotcue is played. Only works for pads whose hotcue exists. While {hwlabel}`SHIFT` is held, pads show their hotcue colors and the selected hotcue is lit brightest. |
| 9 | {hwlabel}`PARAMETER 1` left | Switch to the next lower range (Up → Middle → Down → Up) |
| 9 | {hwlabel}`PARAMETER 1` right | Switch to the next higher range (Down → Middle → Up → Down) |

#### Scratch Bank (Beat Jump) Mode

```{figure} ../../_static/controllers/reloop_ready_pads_beatjump.svg
   :align: center
   :width: 65%
   :figwidth: 100%
   :alt: Reloop Ready Pads in Beat Jump Mode ("Mixxx" layout, default)
   :figclass: pretty-figures

   Beat Jump Mode ("Mixxx" layout, default)
```

```{figure} ../../_static/controllers/reloop_ready_pads_beatjump_alt.svg
   :align: center
   :width: 65%
   :figwidth: 100%
   :alt: Reloop Ready Pads in Beat Jump Mode ("Alternative" layout)
   :figclass: pretty-figures

   Beat Jump Mode ("Alternative" layout)
```

Mixxx has no scratch banks, so this mode is used for beat jumping instead.
Which pad jumps how far depends on the {ref}`Beatjump Pad layout <reloop-ready-settings>` setting.
The smallest jump size is set by the {ref}`loop size setting <reloop-ready-settings>`; the diagrams show the default sizes.

| No. | Control | Function |
| --- | --- | --- |
| 1 - 8 | Cyan Pad | Jump forward (+) or backward (-) by the pad's size in beats (see diagrams above) |
| 9 | {hwlabel}`PARAMETER 1` left | Halve the jump size of each pad (down to 1/32 beat for the smallest jump) |
| 9 | {hwlabel}`PARAMETER 1` right | Double the jump size of each pad (up to 64 beats for the smallest jump) |

#### Loop Roll Mode

```{figure} ../../_static/controllers/reloop_ready_pads_loop_roll.svg
   :align: center
   :width: 65%
   :figwidth: 100%
   :alt: Reloop Ready Pads in Loop Roll Mode (default loop sizes)
   :figclass: pretty-figures

   Loop Roll Mode (default loop sizes)
```

| No. | Control | Function |
| --- | --- | --- |
| 1 - 8 | Green Loop Roll Pad | Do a loop roll of the pad's size while the pad is held. Once released, playback continues where the track would've been. The size of the first pad is set by the {ref}`loop size setting <reloop-ready-settings>`, each following pad doubles it. |
| 9 | {hwlabel}`PARAMETER 1` left | Halve the loop size of each pad |
| 9 | {hwlabel}`PARAMETER 1` right | Double the loop size of each pad |

#### Beat Grid Mode

```{figure} ../../_static/controllers/reloop_ready_pads_beat_grid.svg
   :align: center
   :width: 65%
   :figwidth: 100%
   :alt: Reloop Ready Pads in Beat Grid Mode
   :figclass: pretty-figures

   Beat Grid Mode
```

| No. | Control | Function |
| --- | --- | --- |
| 1 | Blue Pad | Move the {term}`beatgrid` earlier |
| 2 | Blue Pad | Move the {term}`beatgrid` later |
| 3 | Red Pad | Make the {term}`beatgrid` faster (decrease beat distance) |
| 4 | Red Pad | Make the {term}`beatgrid` slower (increase beat distance) |
| 5 | Green Pad | Move all cues earlier |
| 6 | Green Pad | Move all cues later |
| 7 | Cyan Pad | Tap to set the track BPM |
| 8 | Cyan Pad | Align the {term}`beatgrid` to the current playposition |
| 9 | {hwlabel}`PARAMETER 1` / {hwlabel}`PARAMETER 2` | No function! |

(reloop-ready-settings)=

## Mapping Settings

The mapping can be customized in {menuselection}`Preferences --> Controllers --> Reloop Ready`.

| Setting | Description |
| --- | --- |
| Button backlight | Brightness of button LEDs when inactive / active: "Off / Bright", "Off / Dim" or "Dim / Bright" (default). A dim inactive state makes buttons easier to find in the dark. |
| Channel Knobs Assignment | The controller only has 4 knobs per channel for a 3-band EQ, gain and filter. Choose which 4 are mapped: "Filter, Low, High, Gain" (default), "Filter, Low, Mid, Gain", "Filter, Low, Mid, High" or "Low, Mid, High, Gain" |
| Size of the smallest loop | Size of the first pad in the Auto Loop, Loop Roll and Beat Jump pad modes (default: 1 beat). Can also be changed with the {hwlabel}`PARAMETER` buttons. |
| Beatjump Pad layout | Arrangement of the pads in the {ref}`Beat Jump pad mode <reloop-ready-pads>`. "Mixxx" (default): top row jumps forward, bottom row backward. "Alternative": pairs of backward/forward jumps with doubling sizes |
| SHIFT + Loop button action | Action of {hwlabel}`SHIFT` + {hwlabel}`LOOP`: "Tap Tempo" (default, {mixxx:coref}`[ChannelN],tempo_tap`), "Tap BPM (adjust beatgrid)" ({mixxx:coref}`[ChannelN],bpm_tap`) or "Reloop" ({mixxx:coref}`[ChannelN],reloop_toggle`) |
| Tempo Fader neutral correction (Left/Right Center) | On some units the center notch of the tempo fader does not match the neutral tempo. To correct this, start Mixxx with `--developer`, move the fader into the notch, read the deck's `rate` value in the developer tools and enter it here (default: 0.5) |
