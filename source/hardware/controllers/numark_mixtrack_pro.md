(numark-mixtrack-pro)=

# Numark Mixtrack Pro

The **Numark Mixtrack Pro** is functionally identical to the {ref}`Numark Mixtrack <numark-mixtrack>`, but includes a built-in USB audio interface.

This model has been discontinued and was succeeded by the {ref}`Numark Mixtrack Pro 3 <numark-mixtrack-pro-3>`.

- [Manufacturer's product page](http://www.numark.com/product/mixtrackpro)
- [Mixxx forum thread](https://mixxx.discourse.group/t/numark-mixtrack-pro-by-vespadj/32635)

:::{versionadded} 1.8.2
:::

:::{versionchanged} 2.6.x
   Fixed errors and warnings; added new functions with configurable settings.
:::

## Overview

The Mixtrack Pro combines traditional two-deck controls with an integrated sound card for main and headphone outputs.

It is compatible with Mixxx and supports plug-and-play operation on most systems.

(audio-interface)=

## Audio Interface

| # | Name | Function |
| --- | --- | --- |
| 30 | **OUTPUT 1** (RCA) | Main mix output to speakers or amplifier. |
| 29 | **OUTPUT 2** (RCA) | Cue channel for headphone monitoring. |
| 31 | **HEADPHONES** (1/4") | Mirrors the cue channel. |
| 32 | **MIC GAIN** | Controls the microphone level sent to the main mix. |
| 33 | **MIC THROUGH** (1/4") | Mic input directly mixed into the master output (not routed to the computer). |

Typical configuration in Mixxx:

- Channels **1–2**: Master output (stereo)
- Channels **3–4**: Headphones (cue/PFL) (stereo)

## Mapping Description

```{figure} ../../_static/controllers/numark_mixtrack_pro.png
   :align: center
   :width: 100%
   :figwidth: 100%
   :alt: Numark Mixtrack Pro (schematic view)
   :figclass: pretty-figures

   Numark Mixtrack Pro (schematic view)
```

See the tables below for controls descriptions.

### Misc

| # | Name | Function |
| --- | --- | --- |
| 1 | **USB** | Sends and receives control information between the controller and the computer. |
| 8-9 | **BROWSE** / **BACK** | Turn and press. Turn the knob to scroll through tracks in the library.<br><br>In File mode, press to load the highlighted track into the first stopped deck.<br>In Folder mode, scroll library, press to unfold item.<br><br>**BACK** toggles the browse knob between folder navigation and track list modes (indicated by the FOLDER or FILE LEDs). |
| 10 | **LOAD A** / **LOAD B** | Loads the selected track into Deck 1 (A) or Deck 2 (B).<br><br>May only work if the deck is stopped, depending on {menuselection}`Preferences --> Deck --> Loading a track, when deck is playing`.<br>Resets rate/pitch to 0% on load (regardless of slider position). |
| 12 | **MASTER GAIN** fader | Controls the overall output volume. |
| 13 | **CROSSFADER** | Blends audio between Decks 1 and 2. |
| 7 | **CUE MIX** | Blends cue and master signals in the headphone output.<br><br>Turn fully left to hear only the cue signal; fully right to hear only the master mix. |

### Deck

Each of those controls exists in both {term}`decks<deck>` and affects only the corresponding deck.

| # | Name | Function |
| --- | --- | --- |
| 2-3-4 | **TREBLE** / **MID** / **BASS** | Adjusts the high / mid / low-frequency range of the channel.<br><br>*Advanced alternative mapping available at* {ref}`mapping-settings`. |
| 5-6 | **CUE** (round button) / **CUE GAIN** | **CUE** (round button): "PFL". Sends pre-fader audio to the cue channel for headphone monitoring.<br><br>*Advanced alternative mapping available at* {ref}`mapping-settings`.<br><br>**CUE GAIN**: Adjusts the cue channel volume. |
| 11 | **A GAIN** / **B GAIN** fader | Adjusts the channel volume. |
| 14 | **JOG WHEEL** | While stopped: scrubs through the track.<br><br>With **SCRATCH** mode on: the top surface scratches (supports backspin); the edge nudges rate.<br>With **SCRATCH** mode off: nudges rate while playing.<br><br>*Advanced alternative mapping available at* {ref}`mapping-settings`. |
| 15 | **SCRATCH** | Toggles Scratch Mode (LED on when active). |
| 16 | **PLAY / PAUSE** | Starts or pauses playback.<br><br>LED on = playing; LED off = stopped.<br><br>*Advanced alternative mapping available at* {ref}`mapping-settings`. |
| 17 | **STUTTER** | Repositions the BeatGrid for better synchronization.<br><br>*LED blinks at each beat of the grid.* |
| 18 | **CUE** (rectangular button) | When paused: sets the cue point.<br>When playing: returns to the cue point and pauses.<br><br>Hold to play from the cue point temporarily; releasing returns to the cue point.<br>If **PLAY** is pressed before releasing, playback continues.<br><br>*LED blinks on beats during the last 30 seconds of the track.*<br>*Avoid setting cue points too close to the end of the track.* |
| 19 | **SYNC** | Matches tempo and phase to the other deck.<br><br>*If the other deck is stopped, only tempo is synced (not phase).*<br>*LED acts as peak indicator.*<br><br>**SHIFT** *(24) +* **SYNC**: resets pitch to 0%. |
| 20 | **RATE FADER** | Controls playback speed.<br><br>LED lights near 0%.<br><br>*Soft-takeover prevents sudden jumps when hardware/software values differ.* |
| 21 | **PITCH BEND** (– / +) | Operation depends on {ref}`mapping-settings`. |
| 22 | **KEYLOCK** | Preserve key (pitch) on playback speed changes. |
| 23 | **HOT CUE BUTTONS** (1-3) | Printed as **EQ KILL**: **BASS**, **MID**, **TREBLE**.<br><br>Unlit: press to assign a hot cue 1, 2 and 3 at the current position.<br>Lit: press to jump to the stored cue point.<br><br>**SHIFT** *(24) +* **HOTCUE**: clears the hot cue. |
| 24 | **SHIFT** | Also printed as **DELETE**, **VIEW**, **TICK**.<br><br>Enables secondary button functions (LED on).<br>Deactivates automatically after one use.<br><br>Combinations:<br><br>- **SHIFT** + **HOTCUE:** clears Hotcue.<br>- **SHIFT** + **MANUAL:** toggles Quantize ON/OFF.<br>- **SHIFT** + **RELOOP:** clears active loop (`loop_remove`).<br>- **SHIFT** + **SYNC:** resets pitch to 0%.<br><br>*Advanced Alternative Mapping is available at* {ref}`mapping-settings`. |

### FX / Loop

| # | Name | Function |
| --- | --- | --- |
| 25 | **EFFECT** | Toggle current FX on the current channel.<br><br>*Advanced Alternative Mapping is available at* {ref}`mapping-settings`. |
| 26 | **EFFECT SELECT** | Turn to scroll through enabled effects, in Mixxx {menuselection}`Preferences --> Effects --> Visible effects`, and load on-the-fly.<br><br>Press to reset to default the *Quick Effect Super knob*.<br>On the left deck: press, hold, and turn to adjust the *Waveform Zoom*. |
| 27 | **EFFECT CONTROLS** | **LEFT EFFECT CONTROL**: Adjusts the MetaKnob.<br><br>**RIGHT EFFECT CONTROL**: Adjusts Mix (dry/wet) knob for FX. |
| 28 | **MODE** | Switches between **AUTO** Loop and **MANUAL** Loop modes.<br><br>**Auto Loop Mode (LED off):**<br>- **1/2**: creates a 1-beat loop or halves loop length.<br>- **1 BAR**: creates a 4-beat loop or exits the loop.<br>- **2X**: doubles loop length or reloop (exit with *OUT* button).<br><br>**Manual Mode (LED on):**<br>**SHIFT** *(24) + MODE: toggles Quantize (recommended for manual looping).*<br><br>- **IN**: sets loop start point.<br>- **OUT**: sets loop end point and activates loop.<br>- **RELOOP**: reactivates last loop or exits current *manual* loop.<br><br>*Panic or clear:* **SHIFT** *(24) +* **RELOOP**: clears loop (`loop_remove`).<br><br>*Advanced alternative mapping available at* {ref}`mapping-settings`. |

(mapping-settings)=

## Mapping Settings

Check in Mixxx: {menuselection}`Preferences --> Controllers --> MixTrack Pro --> Mapping Settings`.

The following advanced or alternative mappings are available:

- **Play/Pause performs Brake and Soft Start when “SCRATCH LED” is on.**
   *New in Mixxx 2.6.*

- **Edit Loop by Touch-Wheel:** If Scratch LED is off and a loop is active, touching the wheel top, then rotate forward for starting the editing of Loop-IN or rotate backward for Loop-OUT point.

- **PITCH BEND buttons:** follow options available.

    - Rate temp up/down: fine temporarily adjusts playback speed (press and hold).
    - Beat jump *(Default)*: beat jump, value by Mixxx. Hold + Wheel for fast moving on track.
    - Pitch-Key up/down: changes key of track.

- **Quick Effect Super knob on MID knob:** Enables the Quick-Effect super knob (Filter by default) on the MID knob when this modifier is active.

   Options:

    - None (disabled)
    - CUE (PFL) *(default)*
    - SHIFT (VIEW / TICK / DELETE)
    - EFFECT

- **Scratch Sensibility:** *default* 600.

## Known Problems

- The pitch faders on the controller have a very short run, making high-range (+/–10%) adjustments less precise. A ±8% range is recommended.
- Knobs and sliders may need to be moved after Mixxx startup to synchronize hardware and software positions.

## Compatibility

- Works on Windows, macOS, and Linux.
- USB Audio Class compliant (no driver required on macOS or Linux).
- Tested with Mixxx 2.6+.
- For Mixxx 2.5, use `mixxxVersion="2.5+"` in the XML; Mixxx ≥ 2.6 features are not available.

## Credits

- 2010 - [Matteo](https://mixxx.discourse.group/u/matteo), {ref}`Numark Mixtrack <numark-mixtrack>` Mapping Script Functions
- 2011 - James Ralston
- 2011 - [Darío José Freije](https://www.dariofreije.com/)
- 2024 - [Josh Patten](https://github.com/joshpatten) with [PR 12948](https://github.com/mixxxdj/mixxx/pull/12948)
- 2025 - [Vespadj](https://mixxx.discourse.group/u/vespadj)
