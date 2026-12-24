Pioneer DDJ-SX2
===============

The Pioneer DDJ-SX2 is a 4 deck all-in-one controller that provides intuitive control of all of Mixxx's features.

-  `Manufacturer's product page <https://www.pioneerdj.com/en/product/dj-controllers/ddj-sx2/>`__
-  `Forum thread <https://mixxx.discourse.group/t/pioneer-ddj-sx2-mapping/33575>`__
-  `User Manual <https://support.alphatheta.com/en-US/products/4416558363289?section=23>`__
-  `MIDI Messages Manual <https://downloads.support.alphatheta.com/software_info/dj-controllers/DDJ-SX2/DDJ-SX2_List_of_MIDI_Message_E.pdf>`__

.. versionadded:: 2.6

User Options
------------

To change the mapping's user options, go into Mixxx's Controllers Settings and change the options:

-  **PioneerDDJSX2.NeedleSearchBehaviour**: Allow to use needle search when a song is playing. If disabled, you can use :hwlabel:`Shift` + :hwlabel:`NeedleSearch` to use the needle search when a song is playing.
-  **PioneerDDJSX2.LoadBehaviour**: When loading a track onto a deck, disabled all headphone cues from all deck and enable the headphone cue from the loaded deck
-  **PioneerDDJSX2.KeySyncBehaviour**: Enable Alternative Deck Key Sync (Flip Slot Button): Syncs track´s key to the opposite side loaded deck. Gives more control over which deck the key is taken from, useful for multi-deck mixing
-  **PioneerDDJSX2.SoftTakeoverBehaviour**: Disable soft takeover of sliders and knobs when launching Mixxx or switching tracks. Checking this will activate instant updates of the target Mixxx control to the hardware position.
-  **PioneerDDJSX2.ExtendedSorting**: Enable extended library sorting. When enabled, holding a left deck's :hwlabel:`SHIFT` (deck 1 or 3) while pressing :hwlabel:`LOAD` sorts the Library by extra columns (Key, Rating, Grouping, Genre). A right deck's :hwlabel:`SHIFT` (deck 2 or 4) keeps the standard sorting.
-  **PioneerDDJSX2.safeScratchTimeout**: Safe Scratch Timeout (ms) (20ms is the minimum allowed)
-  **PioneerDDJSX2.UseShiftToBreak**: Use :hwlabel:`Play` instead of :hwlabel:`Shift` + :hwlabel:`Play` to brake/soft start.
-  **PioneerDDJSX2.SoftStartTime**: Soft Start Factor (Higher is faster) (disable with -1)
-  **PioneerDDJSX2.BrakeTime**: Brake Factor (Higher is faster) (disable with -1)
-  **PioneerDDJSX2.CenterRedLightsBehavior**: Bar-by-bar central red LED counter (Beat-By-Beat if disabled)
-  **PioneerDDJSX2.CenterWhiteLightsBehavior**: Show track progression instead of rotation in the center white lights.
-  **PioneerDDJSX2.DoNotTrickController**: Do not send Serato mode keep-alive when enabled. Note that center lights, spin alignment and slip flash will not be available.

General Functions
-----------------

====================  ===============  =============================================  =================================================================================================================================
Group                 Figure           Control                                        Description
====================  ===============  =============================================  =================================================================================================================================
5 - BROWSER           2, 3, 4, 5       :hwlabel:`LOAD`                                Loads the highlighted track from the Library into the selected deck
5 - BROWSER           2                :hwlabel:`SHIFT` + :hwlabel:`LOAD`             Sort the current library by BPM
5 - BROWSER           3                :hwlabel:`SHIFT` + :hwlabel:`LOAD`             Sort the current library by song title
5 - BROWSER           4                :hwlabel:`SHIFT` + :hwlabel:`LOAD`             Sort the current library by track number
5 - BROWSER           5                :hwlabel:`SHIFT` + :hwlabel:`LOAD`             Sort the current library by artist
5 - BROWSER           1                Rotary Selector                                Scrolls up/down through the Library list
5 - BROWSER           1                :hwlabel:`SHIFT` + Rotary Selector             Scrolls up/down through the Library list
5 - BROWSER           1                Rotary Selector (press)                        Opens or loads the selected Library item
5 - BROWSER           1                :hwlabel:`SHIFT` + Rotary Selector (press)     Opens or loads the selected Library item
5 - BROWSER           6                :hwlabel:`BACK`                                Moves focus to the Library's left panel (crates, playlists, etc.)
5 - BROWSER           6                :hwlabel:`SHIFT` + :hwlabel:`BACK`             Toggles between 2 or 4 decks
5 - BROWSER           7                :hwlabel:`LOAD PREPARE`                        Preloads track metadata (BPM, Key) and displays waveform preview without loading the track
5 - BROWSER           7                :hwlabel:`SHIFT` + :hwlabel:`LOAD PREPARE`     Toggles the maximized library
3 - MIXER             1                Crossfader                                     Blends audio between decks assigned to side A and side B
3 - MIXER             2                Channel fader                                  Controls the output level of the deck
3 - MIXER             3                TRIM                                           Controls deck gain
3 - MIXER             4                EQ HIGH                                        Controls deck's equalizer/filter high frequencies
3 - MIXER             5                EQ MID                                         Controls deck's equalizer/filter mid frequencies
3 - MIXER             6                EQ LOW                                         Controls deck's equalizer/filter low frequencies
3 - MIXER             4                :hwlabel:`SHIFT` + EQ HIGH                     The first turn will kill the EQ high, turning backwards will re-enable it. Without shifting, put the knob in the middle position to reset the EQ
3 - MIXER             5                :hwlabel:`SHIFT` + EQ MID                      The first turn will kill the EQ mid, turning backwards will re-enable it. Without shifting, put the knob in the middle position to reset the EQ
3 - MIXER             6                :hwlabel:`SHIFT` + EQ LOW                      The first turn will kill the EQ low, turning backwards will re-enable it. Without shifting, put the knob in the middle position to reset the EQ
3 - MIXER             7                :hwlabel:`CUE`                                 Toggles headphone pre-listen (PFL) for the deck
3 - MIXER             7                :hwlabel:`SHIFT` + :hwlabel:`CUE`              Taps adjust the deck tempo (rate) to match your taps; holding the button resets the tempo to the track's original BPM
3 - MIXER             8                :hwlabel:`MASTER LEVEL`                        Controls the hardware master output level (independent from Mixxx)
3 - MIXER             8                :hwlabel:`MASTER CUE`                          Routes the master output signal to the headphones (independent from Mixxx)
3 - MIXER             8                :hwlabel:`SHIFT` + :hwlabel:`MASTER CUE`       Enables split-cue mode (cue in one ear, master in the other)
3 - MIXER             1                Crossfader Assign                              Crossfader assignment, deck to crossfader (left (A), right (B) or center (THRU))
3 - MIXER             13               :hwlabel:`HEADPHONES MIX`                      Controls headphone's audio source (cue, main) (independent from Mixxx)
3 - MIXER             11               Sampler Volume                                 Controls the global output level of all sampler slots
3 - MIXER             15               :hwlabel:`BOOTH MONITOR LEVEL`                 Controls the hardware booth output level (independent from Mixxx)
4 - FRONT PANEL       1                Crossfader curve                               Adjusts the hardware crossfader response curve (smooth to sharp)
4 - FRONT PANEL       2                :hwlabel:`INPUT SELECT`                        Selects the physical input source for the deck (PC, MIC, CD, PHONO, LINE) (independent from Mixxx)
1 - DECK              25               :hwlabel:`PANEL SELECT`                        Shows or hides the Sampler panel and the Effects rack in Mixxx
====================  ===============  =============================================  =================================================================================================================================

.. note::
   The :hwlabel:`MASTER LEVEL`, :hwlabel:`MASTER CUE`, :hwlabel:`HEADPHONE MIX`, :hwlabel:`BOOTH MONITOR LEVEL` and :hwlabel:`INPUT SELECT` controls directly affect the controller's sound card, so adjusting these will not change anything on screen in Mixxx.


Deck Functions
--------------

The controls listed here are documented in Section 1 ("Deck") of the owner's manual.

===============  =============================================  =================================================================================================================================
Figure           Control                                        Description
===============  =============================================  =================================================================================================================================
1                :hwlabel:`PLAY/PAUSE`                          Starts or stops playback at the current playhead position
1                :hwlabel:`SHIFT` + :hwlabel:`PLAY/PAUSE`       Starts or stops playback using brake/soft-start
2                :hwlabel:`CUE`                                 Sets a cue point or returns playback to the stored cue point depending on deck state
2                :hwlabel:`SHIFT` + :hwlabel:`CUE`              Instantly jumps to the beginning of the track and stops playback
3                Jog Wheel (platter)                            Vinyl mode ON: scratch when pressed and rotated. Vinyl mode OFF: performs pitch bend.
3                :hwlabel:`SHIFT` + Jog Wheel (platter)         Moves the playhead quickly through the track for fast navigation
3                Jog Wheel (side)                               Applies temporary pitch bend when rotated
3                :hwlabel:`SHIFT` + Jog Wheel (side)            Moves the playhead quickly through the track for fast navigation
4                :hwlabel:`TEMPO`                               Adjusts the deck's playback speed (pitch/tempo)
5                :hwlabel:`KEYLOCK`                             Toggles keylock to maintain musical key when changing tempo, holding the button will reset the tempo to the default value of the track
5                :hwlabel:`SHIFT` + :hwlabel:`KEYLOCK`          Toggles between for values for the tempo range : +/-8 ; +/-16 ; +/-32 ; +/-64
6                :hwlabel:`NEEDLE SEARCH`                       Jumps to the corresponding absolute position in the track when track is not playing (A setting can allow jumping when a track is playing)
6                :hwlabel:`SHIFT` + :hwlabel:`NEEDLE SEARCH`    Jumps to the corresponding absolute position in the track at any time
7                :hwlabel:`DECK 1`                              Switches left deck to DECK 1 control and illumination
8                :hwlabel:`DECK 2`                              Switches right deck to DECK 2 control and illumination
9                :hwlabel:`DECK 3`                              Switches left deck to DECK 3 control and illumination
10               :hwlabel:`DECK 4`                              Switches right deck to DECK 4 control and illumination
11               :hwlabel:`SYNC`                                Toggles beat sync for the deck
11               :hwlabel:`SHIFT` + :hwlabel:`SYNC`             Toggles sync lock mode for continuous tempo alignment
12               :hwlabel:`AUTO LOOP`                           Creates and activates an automatic loop at the current play position
12               :hwlabel:`SHIFT` + :hwlabel:`AUTO LOOP`        Activates or deactivates the currently defined loop
13               :hwlabel:`LOOP 1/2X`                           Halves the length of the active loop
13               :hwlabel:`SHIFT` + :hwlabel:`LOOP 1/2X`        Moves the active loop one beat backward
14               :hwlabel:`LOOP 2X`                             Doubles the length of the active loop
14               :hwlabel:`SHIFT` + :hwlabel:`LOOP 2X`          Moves the active loop one beat forward
15               :hwlabel:`LOOP IN`                             Sets or adjusts the loop-in point
15               :hwlabel:`SHIFT` + :hwlabel:`LOOP IN`          Activates the current loop, jumps to the loop-in point, and stops playback
16               :hwlabel:`LOOP OUT`                            Sets or adjusts the loop-out point
16               :hwlabel:`SHIFT` + :hwlabel:`LOOP OUT`         Toggles reloop/exit for the active loop
18               :hwlabel:`SLIP`                                Enables slip mode, allowing temporary actions without altering track position
18               :hwlabel:`SHIFT` + :hwlabel:`SLIP`             Enables or disables the Vinyl mode for the current Deck (LED ON = Vinyl mode ON, LED OFF = Vinyl mode OFF)
17               :hwlabel:`CENSOR`                              Performs a temporary reverse roll while held
17               :hwlabel:`SHIFT` + :hwlabel:`CENSOR`           Toggles continuous reverse playback
19               :hwlabel:`GRID ADJUST`                         Adjusts the beatgrid tempo up or down
19               :hwlabel:`SHIFT` + :hwlabel:`GRID ADJUST`      Sets/translates the beatgrid to the current play position
20               :hwlabel:`GRID SLIDE`                          Hold and touch/rotate Jog dial to set/translate beat grid earlier/later
20               :hwlabel:`SHIFT` + :hwlabel:`GRID SLIDE`       Resets the beatgrid to its previous state.
25               :hwlabel:`SLOT`                                Sync Key between decks
25               :hwlabel:`SHIFT` + :hwlabel:`SLOT`             Reset to normal key (reset pitch)
26               :hwlabel:`REC`                                 Set the track key down (Pitch)
26               :hwlabel:`SHIFT` + :hwlabel:`REC`              Set the Repeat mode for the track
27               :hwlabel:`START`                               Set the track key up (Pitch)
27               :hwlabel:`SHIFT` + :hwlabel:`START`            No function
21               :hwlabel:`SHIFT`                               Enables access to secondary (shifted) controls, no direct function
===============  =============================================  =================================================================================================================================


Effect Functions
----------------

This controller mapping uses the :ref:`standard Mixxx mapping for effects sections on controllers <controller-effects-mapping>`.
The controls listed here are documented in Section 2 ("Effects") of the owner's manual.

===============  =========================================  =================================================================================================================================
Figure           Control                                    Description
===============  =========================================  =================================================================================================================================
1 (L)            :hwlabel:`FX1-1`                           Focused effect none: Controls EffectRack1-EffectUnit1/3-Effect1 meta, Focused effect 1..3: Controls effect parameter 1 of  effect in EffectRack1-EffectUnit1/3
1 (L)            :hwlabel:`SHIFT` + :hwlabel:`FX1-1`        No function
1 (R)            :hwlabel:`FX2-1`                           Focused effect none: Controls EffectRack1-EffectUnit2/4-Effect1 meta, Focused effect 1..3: Controls effect parameter 1 of focused effect in EffectRack1-EffectUnit2/4
1 (R)            :hwlabel:`SHIFT` + :hwlabel:`FX2-1`        No function
2 (L)            :hwlabel:`FX1-2`                           Focused effect none: Controls EffectRack1-EffectUnit1/3-Effect2 meta, Focused effect 1..3: Controls effect parameter 2 of focused effect in EffectRack1-EffectUnit1/3
2 (L)            :hwlabel:`SHIFT` + :hwlabel:`FX1-2`        No function
2 (R)            :hwlabel:`FX2-2`                           Focused effect none: Controls EffectRack1-EffectUnit2/4-Effect2 meta, Focused effect 1..3: Controls effect parameter 2 of focused effect in EffectRack1-EffectUnit2/4
2 (R)            :hwlabel:`SHIFT` + :hwlabel:`FX2-2`        No function
3 (L)            :hwlabel:`FX1-3`                           Focused effect none: Controls EffectRack1-EffectUnit1/3-Effect3 meta, Focused effect 1..3: Controls effect parameter 3 of focused effect in EffectRack1-EffectUnit1/3
3 (L)            :hwlabel:`SHIFT` + :hwlabel:`FX1-3`        No function
3 (R)            :hwlabel:`FX2-3`                           Focused effect none: Controls EffectRack1-EffectUnit2/4-Effect3 meta, Focused effect 1..3: Controls effect parameter 3 of focused effect in EffectRack1-EffectUnit2/4
3 (R)            :hwlabel:`SHIFT` + :hwlabel:`FX2-3`        No function
4 (L)            :hwlabel:`FX1 BEATS`                       Turn: Wet/Dry mix. Click: advance the FX edit (next group of 3 parameters, then the next effect once it has no more). Hold ~1s: back to normal mode. In edit mode, the edited effect's ON button and the TAP button blink, and the FX rack panel opens with the parameters shown
4 (R)            :hwlabel:`FX2 BEATS`                       Turn: Wet/Dry mix. Click: advance the FX edit (next group of 3 parameters, then the next effect once it has no more). Hold ~1s: back to normal mode. In edit mode, the edited effect's ON button and the TAP button blink, and the FX rack panel opens with the parameters shown
4 (L)            :hwlabel:`SHIFT` + :hwlabel:`FX1 BEATS`    Turn: cycle the effect loaded in the edited slot (next/previous in that slot's effect list). Press: cycle the parameter set
4 (R)            :hwlabel:`SHIFT` + :hwlabel:`FX2 BEATS`    Turn: cycle the effect loaded in the edited slot (next/previous in that slot's effect list). Press: cycle the parameter set
5 (L)            :hwlabel:`FX1-1 ON`                        Toggles EffectRack1-EffectUnit1/3-Effect1
5 (L)            :hwlabel:`SHIFT` + :hwlabel:`FX1-1 ON`     Cycles the effect loaded in FX1 slot 1
5 (R)            :hwlabel:`FX2-1 ON`                        Toggles EffectRack1-EffectUnit2/4-Effect1
5 (R)            :hwlabel:`SHIFT` + :hwlabel:`FX2-1 ON`     Cycles the effect loaded in FX2 slot 1
6 (L)            :hwlabel:`FX1-2 ON`                        Toggles EffectRack1-EffectUnit1/3-Effect2
6 (L)            :hwlabel:`SHIFT` + :hwlabel:`FX1-2 ON`     Cycles the effect loaded in FX1 slot 2
6 (R)            :hwlabel:`FX2-2 ON`                        Toggles EffectRack1-EffectUnit2/4-Effect2
6 (R)            :hwlabel:`SHIFT` + :hwlabel:`FX2-2 ON`     Cycles the effect loaded in FX2 slot 2
7 (L)            :hwlabel:`FX1-3 ON`                        Toggles EffectRack1-EffectUnit1/3-Effect3
7 (L)            :hwlabel:`SHIFT` + :hwlabel:`FX1-3 ON`     Cycles the effect loaded in FX1 slot 3
7 (R)            :hwlabel:`FX2-3 ON`                        Toggles EffectRack1-EffectUnit2/4-Effect3
7 (R)            :hwlabel:`SHIFT` + :hwlabel:`FX2-3 ON`     Cycles the effect loaded in FX2 slot 3
8 (L)            :hwlabel:`FX1 TAP`                         Sets whether to mix as wet/dry or wet+dry for FX1
8 (R)            :hwlabel:`FX2 TAP`                         Sets whether to mix as wet/dry or wet+dry for FX2
8 (L)            :hwlabel:`SHIFT` + :hwlabel:`FX1 TAP`      Expand or collapse the FX1 effect panel
8 (R)            :hwlabel:`SHIFT` + :hwlabel:`FX2 TAP`      Expand or collapse the FX2 effect panel
9, 10, 11, 12    :hwlabel:`FX1 ASSIGN`                      Assign EffectRack1-EffectUnit1/3 to specific deck
13, 14, 15, 16   :hwlabel:`FX2 ASSIGN`                      Assign EffectRack1-EffectUnit2/4 to specific deck
17, 18, 19, 20   :hwlabel:`FILTER`                          Control QuickEffectRack1 super1 knob (e.g. moog filter)
17, 18, 19, 20   :hwlabel:`SHIFT` + :hwlabel:`FILTER`       The first turn will kill the quick effet super knob, turning backwards will re-enable it. Without shifting, put the knob in the middle position to reset the effect
===============  =========================================  =================================================================================================================================

.. note::
  Clicking :hwlabel:`BEATS` moves that FX section into **edit mode**, where the three knobs adjust the parameters of a single effect instead of selecting effects. Each further click advances to the next group of 3 parameters, and once an effect has no more parameters it moves on to the next effect. Turning :hwlabel:`SHIFT` + :hwlabel:`BEATS` while editing cycles the effect loaded in the currently edited slot (next or previous in that slot's effect list). While in edit mode, the ON button of the edited effect and the TAP button blink, the FX rack panel opens, and the effect parameters are revealed so you can see what is being changed. To leave edit mode quickly (for example if it was entered by mistake), hold :hwlabel:`BEATS` for about one second.

Performance Pads
----------------

The performance pads support multiple different modes.
The controls listed here are documented in Section 6 ("Performance Pads") of the owner's manual.

===============  =============================================  =================================================================================================================================
Figure           Control                                        Description
===============  =============================================  =================================================================================================================================
9                :hwlabel:`HOT CUE` mode                        Switches pad control and illumination to :ref:`HOT CUE mode <pioneer-DDJ-SX2-hotcuemode>`
9                :hwlabel:`SHIFT` + :hwlabel:`HOT CUE` mode     Switches pad control and illumination to :ref:`CUE LOOP mode <pioneer-DDJ-SX2-cueloopmode>`
9                Long press + :hwlabel:`HOT CUE` mode           Enable or disable Quantize function. The Grid SET LED will turn on or off depending on the Quantize state.
10               :hwlabel:`ROLL` mode                           Switches pad control and illumination to :ref:`ROLL mode <pioneer-DDJ-SX2-rollmode>`
10               :hwlabel:`SHIFT` + :hwlabel:`ROLL` mode        Switches pad control and illumination to :ref:`SAVED LOOP mode <pioneer-DDJ-SX2-savedloopmode>`
11               :hwlabel:`SLICER` mode                         Switches pad control and illumination to :ref:`SLICER mode <pioneer-DDJ-SX2-slicermode>`, in SLICER mode switches between continuous slice mode and loop slice mode
11               :hwlabel:`SHIFT` + :hwlabel:`SLICER` mode      Switches pad control and illumination to :ref:`SLICER LOOP mode <pioneer-DDJ-SX2-slicerloopmode>`, in SLICER mode switches between continuous slice mode and loop slice mode
12               :hwlabel:`SAMPLER` mode                        Switches pad control and illumination to :ref:`SAMPLER mode <pioneer-DDJ-SX2-samplermode>`
12               :hwlabel:`SHIFT` + :hwlabel:`SAMPLER` mode     Switches pad control and illumination to :ref:`VELOCITY SAMPLER mode <pioneer-DDJ-SX2-velocitysamplermode>`
===============  =============================================  =================================================================================================================================


.. _pioneer-DDJ-SX2-hotcuemode:

HOT CUE Mode
~~~~~~~~~~~~

===============  =============================================  =================================================================================================================================
Figure           Control                                        Description
===============  =============================================  =================================================================================================================================
1                :hwlabel:`PAD 1`                               Sets or triggers Hot Cue 1
1                :hwlabel:`SHIFT` + :hwlabel:`PAD 1`            Clear Hot cue 1
2                :hwlabel:`PAD 2`                               Sets or triggers Hot Cue 2
2                :hwlabel:`SHIFT` + :hwlabel:`PAD 2`            Clear Hot cue 2
3                :hwlabel:`PAD 3`                               Sets or triggers Hot Cue 3
3                :hwlabel:`SHIFT` + :hwlabel:`PAD 3`            Clear Hot cue 3
4                :hwlabel:`PAD 4`                               Sets or triggers Hot Cue 4
4                :hwlabel:`SHIFT` + :hwlabel:`PAD 4`            Clear Hot cue 4
5                :hwlabel:`PAD 5`                               Sets or triggers Hot Cue 5
5                :hwlabel:`SHIFT` + :hwlabel:`PAD 5`            Clear Hot cue 5
6                :hwlabel:`PAD 6`                               Sets or triggers Hot Cue 6
6                :hwlabel:`SHIFT` + :hwlabel:`PAD 6`            Clear Hot cue 6
7                :hwlabel:`PAD 7`                               Sets or triggers Hot Cue 7
7                :hwlabel:`SHIFT` + :hwlabel:`PAD 7`            Clear Hot cue 7
8                :hwlabel:`PAD 8`                               Sets or triggers Hot Cue 8
8                :hwlabel:`SHIFT` + :hwlabel:`PAD 8`            Clear Hot cue 8
13               :hwlabel:`PARAMETER LEFT`                      No function
13               :hwlabel:`SHIFT` + :hwlabel:`PARAMETER LEFT`   No function
14               :hwlabel:`PARAMETER RIGHT`                     No function
14               :hwlabel:`SHIFT` + :hwlabel:`PARAMETER RIGHT`  No function
===============  =============================================  =================================================================================================================================


.. _pioneer-DDJ-SX2-cueloopmode:

CUE LOOP Mode
~~~~~~~~~~~~~

This mode is entered with :hwlabel:`SHIFT` + :hwlabel:`HOT CUE`, the DDJ-SX2 has no dedicated CUE LOOP button.
In this mode, the pads set or trigger hotcues 9 to 16 with a loop enabled and saved.

===============  =============================================  =================================================================================================================================
Figure           Control                                        Description
===============  =============================================  =================================================================================================================================
1                :hwlabel:`PAD 1`                               Set/activate Hot cue 9
1                :hwlabel:`SHIFT` + :hwlabel:`PAD 1`            Clear Hot cue 9
2                :hwlabel:`PAD 2`                               Set/activate Hot cue 10
2                :hwlabel:`SHIFT` + :hwlabel:`PAD 2`            Clear Hot cue 10
3                :hwlabel:`PAD 3`                               Set/activate Hot cue 11
3                :hwlabel:`SHIFT` + :hwlabel:`PAD 3`            Clear Hot cue 11
4                :hwlabel:`PAD 4`                               Set/activate Hot cue 12
4                :hwlabel:`SHIFT` + :hwlabel:`PAD 4`            Clear Hot cue 12
5                :hwlabel:`PAD 5`                               Set/activate Hot cue 13
5                :hwlabel:`SHIFT` + :hwlabel:`PAD 5`            Clear Hot cue 13
6                :hwlabel:`PAD 6`                               Set/activate Hot cue 14
6                :hwlabel:`SHIFT` + :hwlabel:`PAD 6`            Clear Hot cue 14
7                :hwlabel:`PAD 7`                               Set/activate Hot cue 15
7                :hwlabel:`SHIFT` + :hwlabel:`PAD 7`            Clear Hot cue 15
8                :hwlabel:`PAD 8`                               Set/activate Hot cue 16
8                :hwlabel:`SHIFT` + :hwlabel:`PAD 8`            Clear Hot cue 16
13               :hwlabel:`PARAMETER LEFT`                      No function
13               :hwlabel:`SHIFT` + :hwlabel:`PARAMETER LEFT`   No function
14               :hwlabel:`PARAMETER RIGHT`                     No function
14               :hwlabel:`SHIFT` + :hwlabel:`PARAMETER RIGHT`  No function
===============  =============================================  =================================================================================================================================


.. _pioneer-DDJ-SX2-rollmode:

ROLL Mode
~~~~~~~~~

In ROLL mode, the upper row of pads (1-4) controls the beatloop roll and the lower row (5-8) performs beat jumps.
The four upper pads always control a window of four roll lengths (default: 1/2, 1, 2, 4 beats).
Hold a pad to roll for the displayed length; the roll stops when the pad is released.
Press :hwlabel:`SHIFT` + a pad to activate a roll of the displayed length; it keeps running and its pad LED stays on.
The pad LED of the active roll follows the window when it is swiped, so the active length is always visible.
Use the :hwlabel:`PARAMETER LEFT` and :hwlabel:`PARAMETER RIGHT` buttons (with or without :hwlabel:`SHIFT`) to swipe this window two lengths at a time to lower or higher lengths.
Only the four displayed lengths are reachable at any time, and the pads control the displayed ones.
The ROLL mode button LED changes color to indicate the current window position (one color per position, see table below).

=======  ==============================
Window   Lengths (beats)
=======  ==============================
1        1/32, 1/16, 1/8, 1/4
2        1/8, 1/4, 1/2, 1
3        1/2, 1, 2, 4 (default)
4        2, 4, 8, 16
5        8, 16, 32, 64
=======  ==============================

===============  =============================================  =================================================================================================================================
Figure           Control                                        Description
===============  =============================================  =================================================================================================================================
1                :hwlabel:`PAD 1`                               Rolls the beatloop of the first displayed length (default: 1/2 beats) while held, stops on release
2                :hwlabel:`PAD 2`                               Rolls the beatloop of the second displayed length (default: 1 beat) while held, stops on release
3                :hwlabel:`PAD 3`                               Rolls the beatloop of the third displayed length (default: 2 beats) while held, stops on release
4                :hwlabel:`PAD 4`                               Rolls the beatloop of the fourth displayed length (default: 4 beats) while held, stops on release
1                :hwlabel:`SHIFT` + :hwlabel:`PAD 1`            Activates the beatloop roll of the first displayed length (default: 1/2 beats). The roll keeps running and the pad LED stays on
2                :hwlabel:`SHIFT` + :hwlabel:`PAD 2`            Activates the beatloop roll of the second displayed length (default: 1 beat). The roll keeps running and the pad LED stays on
3                :hwlabel:`SHIFT` + :hwlabel:`PAD 3`            Activates the beatloop roll of the third displayed length (default: 2 beats). The roll keeps running and the pad LED stays on
4                :hwlabel:`SHIFT` + :hwlabel:`PAD 4`            Activates the beatloop roll of the fourth displayed length (default: 4 beats). The roll keeps running and the pad LED stays on
5                :hwlabel:`PAD 5`                               Beat jump backward by the current jump amount
6                :hwlabel:`PAD 6`                               Decreases the beat jump amount
7                :hwlabel:`PAD 7`                               Increases the beat jump amount
8                :hwlabel:`PAD 8`                               Beat jump forward by the current jump amount
5                :hwlabel:`SHIFT` + :hwlabel:`PAD 5`            No function
6                :hwlabel:`SHIFT` + :hwlabel:`PAD 6`            No function
7                :hwlabel:`SHIFT` + :hwlabel:`PAD 7`            No function
8                :hwlabel:`SHIFT` + :hwlabel:`PAD 8`            No function
13               :hwlabel:`PARAMETER LEFT`                      Swipes the roll length window two lengths down (ROLL mode button LED changes color)
13               :hwlabel:`SHIFT` + :hwlabel:`PARAMETER LEFT`   Swipes the roll length window two lengths down (ROLL mode button LED changes color)
14               :hwlabel:`PARAMETER RIGHT`                     Swipes the roll length window two lengths up (ROLL mode button LED changes color)
14               :hwlabel:`SHIFT` + :hwlabel:`PARAMETER RIGHT`  Swipes the roll length window two lengths up (ROLL mode button LED changes color)
===============  =============================================  =================================================================================================================================


.. _pioneer-DDJ-SX2-savedloopmode:

SAVED LOOP Mode
~~~~~~~~~~~~~~~

In this mode, the pads toggle saved loops.

===============  =============================================  =================================================================================================================================
Figure           Control                                        Description
===============  =============================================  =================================================================================================================================
1                :hwlabel:`PAD 1`                               Toggles the saved loop of 1/2 beat
1                :hwlabel:`SHIFT` + :hwlabel:`PAD 1`            No function
2                :hwlabel:`PAD 2`                               Toggles the saved loop of 1 beat
2                :hwlabel:`SHIFT` + :hwlabel:`PAD 2`            No function
3                :hwlabel:`PAD 3`                               Toggles the saved loop of 2 beats
3                :hwlabel:`SHIFT` + :hwlabel:`PAD 3`            No function
4                :hwlabel:`PAD 4`                               Toggles the saved loop of 4 beats
4                :hwlabel:`SHIFT` + :hwlabel:`PAD 4`            No function
5                :hwlabel:`PAD 5`                               Toggles the saved loop of 8 beats
5                :hwlabel:`SHIFT` + :hwlabel:`PAD 5`            No function
6                :hwlabel:`PAD 6`                               Toggles the saved loop of 16 beats
6                :hwlabel:`SHIFT` + :hwlabel:`PAD 6`            No function
7                :hwlabel:`PAD 7`                               Toggles the saved loop of 32 beats
7                :hwlabel:`SHIFT` + :hwlabel:`PAD 7`            No function
8                :hwlabel:`PAD 8`                               Toggles the saved loop of 64 beats
8                :hwlabel:`SHIFT` + :hwlabel:`PAD 8`            No function
13               :hwlabel:`PARAMETER LEFT`                      No function
13               :hwlabel:`SHIFT` + :hwlabel:`PARAMETER LEFT`   No function
14               :hwlabel:`PARAMETER RIGHT`                     No function
14               :hwlabel:`SHIFT` + :hwlabel:`PARAMETER RIGHT`  No function
===============  =============================================  =================================================================================================================================


.. _pioneer-DDJ-SX2-slicermode:

SLICER Mode
~~~~~~~~~~~

This mode is used as a beatjump, pads 1-4 jump forward and pads 5-8 jump backward. The jump size depends on the pad position and the parameter set.

===============  =============================================  =================================================================================================================================
Figure           Control                                        Description
===============  =============================================  =================================================================================================================================
1                :hwlabel:`PAD 1`                               Beat jump forward
1                :hwlabel:`SHIFT` + :hwlabel:`PAD 1`            No function
2                :hwlabel:`PAD 2`                               Beat jump forward
2                :hwlabel:`SHIFT` + :hwlabel:`PAD 2`            No function
3                :hwlabel:`PAD 3`                               Beat jump forward
3                :hwlabel:`SHIFT` + :hwlabel:`PAD 3`            No function
4                :hwlabel:`PAD 4`                               Beat jump forward
4                :hwlabel:`SHIFT` + :hwlabel:`PAD 4`            No function
5                :hwlabel:`PAD 5`                               Beat jump backward
5                :hwlabel:`SHIFT` + :hwlabel:`PAD 5`            No function
6                :hwlabel:`PAD 6`                               Beat jump backward
6                :hwlabel:`SHIFT` + :hwlabel:`PAD 6`            No function
7                :hwlabel:`PAD 7`                               Beat jump backward
7                :hwlabel:`SHIFT` + :hwlabel:`PAD 7`            No function
8                :hwlabel:`PAD 8`                               Beat jump backward
8                :hwlabel:`SHIFT` + :hwlabel:`PAD 8`            No function
13               :hwlabel:`PARAMETER LEFT`                      Decreases the beat jump size
13               :hwlabel:`SHIFT` + :hwlabel:`PARAMETER LEFT`   No function
14               :hwlabel:`PARAMETER RIGHT`                     Increases the beat jump size
14               :hwlabel:`SHIFT` + :hwlabel:`PARAMETER RIGHT`  No function
===============  =============================================  =================================================================================================================================


.. _pioneer-DDJ-SX2-slicerloopmode:

SLICER LOOP Mode
~~~~~~~~~~~~~~~~

Same as SLICER mode for now.

===============  =============================================  =================================================================================================================================
Figure           Control                                        Description
===============  =============================================  =================================================================================================================================
1                :hwlabel:`PAD 1`                               Beat jump forward
1                :hwlabel:`SHIFT` + :hwlabel:`PAD 1`            No function
2                :hwlabel:`PAD 2`                               Beat jump forward
2                :hwlabel:`SHIFT` + :hwlabel:`PAD 2`            No function
3                :hwlabel:`PAD 3`                               Beat jump forward
3                :hwlabel:`SHIFT` + :hwlabel:`PAD 3`            No function
4                :hwlabel:`PAD 4`                               Beat jump forward
4                :hwlabel:`SHIFT` + :hwlabel:`PAD 4`            No function
5                :hwlabel:`PAD 5`                               Beat jump backward
5                :hwlabel:`SHIFT` + :hwlabel:`PAD 5`            No function
6                :hwlabel:`PAD 6`                               Beat jump backward
6                :hwlabel:`SHIFT` + :hwlabel:`PAD 6`            No function
7                :hwlabel:`PAD 7`                               Beat jump backward
7                :hwlabel:`SHIFT` + :hwlabel:`PAD 7`            No function
8                :hwlabel:`PAD 8`                               Beat jump backward
8                :hwlabel:`SHIFT` + :hwlabel:`PAD 8`            No function
13               :hwlabel:`PARAMETER LEFT`                      No function
13               :hwlabel:`SHIFT` + :hwlabel:`PARAMETER LEFT`   No function
14               :hwlabel:`PARAMETER RIGHT`                     No function
14               :hwlabel:`SHIFT` + :hwlabel:`PARAMETER RIGHT`  No function
===============  =============================================  =================================================================================================================================

.. _pioneer-DDJ-SX2-samplermode:

SAMPLER Mode
~~~~~~~~~~~~

===============  =============================================  =================================================================================================================================
Figure           Control                                        Description
===============  =============================================  =================================================================================================================================
1                :hwlabel:`PAD 1`                               Sample deck index 1 (according sampler bank) - empty: Load selected track into sample deck, track loaded: start play (default, see user options) sample deck
1                :hwlabel:`SHIFT` + :hwlabel:`PAD 1`            Sample deck index 1 (according sampler bank) - playing: stop sample deck playback, stopped: eject sample
2                :hwlabel:`PAD 2`                               Sample deck index 2 (according sampler bank) - empty: Load selected track into sample deck, track loaded: start play (default, see user options) sample deck
2                :hwlabel:`SHIFT` + :hwlabel:`PAD 2`            Sample deck index 2 (according sampler bank) - playing: stop sample deck playback, stopped: eject sample
3                :hwlabel:`PAD 3`                               Sample deck index 3 (according sampler bank) - empty: Load selected track into sample deck, track loaded: start play (default, see user options) sample deck
3                :hwlabel:`SHIFT` + :hwlabel:`PAD 3`            Sample deck index 3 (according sampler bank) - playing: stop sample deck playback, stopped: eject sample
4                :hwlabel:`PAD 4`                               Sample deck index 4 (according sampler bank) - empty: Load selected track into sample deck, track loaded: start play (default, see user options) sample deck
4                :hwlabel:`SHIFT` + :hwlabel:`PAD 4`            Sample deck index 4 (according sampler bank) - playing: stop sample deck playback, stopped: eject sample
5                :hwlabel:`PAD 5`                               Sample deck index 5 (according sampler bank) - empty: Load selected track into sample deck, track loaded: start play (default, see user options) sample deck
5                :hwlabel:`SHIFT` + :hwlabel:`PAD 5`            Sample deck index 5 (according sampler bank) - playing: stop sample deck playback, stopped: eject sample
6                :hwlabel:`PAD 6`                               Sample deck index 6 (according sampler bank) - empty: Load selected track into sample deck, track loaded: start play (default, see user options) sample deck
6                :hwlabel:`SHIFT` + :hwlabel:`PAD 6`            Sample deck index 6 (according sampler bank) - playing: stop sample deck playback, stopped: eject sample
7                :hwlabel:`PAD 7`                               Sample deck index 7 (according sampler bank) - empty: Load selected track into sample deck, track loaded: start play (default, see user options) sample deck
7                :hwlabel:`SHIFT` + :hwlabel:`PAD 7`            Sample deck index 7 (according sampler bank) - playing: stop sample deck playback, stopped: eject sample
8                :hwlabel:`PAD 8`                               Sample deck index 8 (according sampler bank) - empty: Load selected track into sample deck, track loaded: start play (default, see user options) sample deck
8                :hwlabel:`SHIFT` + :hwlabel:`PAD 8`            Sample deck index 8 (according sampler bank) - playing: stop sample deck playback, stopped: eject sample
13               :hwlabel:`PARAMETER LEFT`                      Selects previous sampler bank (Up to 64 samples)
13               :hwlabel:`SHIFT` + :hwlabel:`PARAMETER LEFT`   No function
14               :hwlabel:`PARAMETER RIGHT`                     Selects next sampler bank (Up to 64 samples)
14               :hwlabel:`SHIFT` + :hwlabel:`PARAMETER RIGHT`  No function
===============  =============================================  =================================================================================================================================

.. _pioneer-DDJ-SX2-velocitysamplermode:

VELOCITY SAMPLER Mode
~~~~~~~~~~~~~~~~~~~~~

Same as SAMPLER mode, but with Velocity on the pads, the pad pressure sets the sample gain.

===============  =============================================  =================================================================================================================================
Figure           Control                                        Description
===============  =============================================  =================================================================================================================================
1                :hwlabel:`PAD 1`                               Same as SAMPLER mode PAD 1, the pad pressure sets the sample gain
1                :hwlabel:`SHIFT` + :hwlabel:`PAD 1`            Same as SAMPLER mode, stop sample deck playback or eject sample
2                :hwlabel:`PAD 2`                               Same as SAMPLER mode PAD 2, the pad pressure sets the sample gain
2                :hwlabel:`SHIFT` + :hwlabel:`PAD 2`            Same as SAMPLER mode, stop sample deck playback or eject sample
3                :hwlabel:`PAD 3`                               Same as SAMPLER mode PAD 3, the pad pressure sets the sample gain
3                :hwlabel:`SHIFT` + :hwlabel:`PAD 3`            Same as SAMPLER mode, stop sample deck playback or eject sample
4                :hwlabel:`PAD 4`                               Same as SAMPLER mode PAD 4, the pad pressure sets the sample gain
4                :hwlabel:`SHIFT` + :hwlabel:`PAD 4`            Same as SAMPLER mode, stop sample deck playback or eject sample
5                :hwlabel:`PAD 5`                               Same as SAMPLER mode PAD 5, the pad pressure sets the sample gain
5                :hwlabel:`SHIFT` + :hwlabel:`PAD 5`            Same as SAMPLER mode, stop sample deck playback or eject sample
6                :hwlabel:`PAD 6`                               Same as SAMPLER mode PAD 6, the pad pressure sets the sample gain
6                :hwlabel:`SHIFT` + :hwlabel:`PAD 6`            Same as SAMPLER mode, stop sample deck playback or eject sample
7                :hwlabel:`PAD 7`                               Same as SAMPLER mode PAD 7, the pad pressure sets the sample gain
7                :hwlabel:`SHIFT` + :hwlabel:`PAD 7`            Same as SAMPLER mode, stop sample deck playback or eject sample
8                :hwlabel:`PAD 8`                               Same as SAMPLER mode PAD 8, the pad pressure sets the sample gain
8                :hwlabel:`SHIFT` + :hwlabel:`PAD 8`            Same as SAMPLER mode, stop sample deck playback or eject sample
13               :hwlabel:`PARAMETER LEFT`                      Selects previous sampler bank (Up to 64 samples)
13               :hwlabel:`SHIFT` + :hwlabel:`PARAMETER LEFT`   No function
14               :hwlabel:`PARAMETER RIGHT`                     Selects next sampler bank (Up to 64 samples)
14               :hwlabel:`SHIFT` + :hwlabel:`PARAMETER RIGHT`  No function
===============  =============================================  =================================================================================================================================

Troubleshooting
---------------

If you experience any strange behavior of a button or a LED (e.g. wheel LEDs not working), make sure your controller is set up correctly to work with Mixxx. The DDJ-SX2 provides several settings, which
can be changed in a special *Utility-Mode*. **Please look up the official manual before changing anything in Utility-Mode.**

Utility-Mode
~~~~~~~~~~~~

-  Disconnect USB-cable.
-  Switch off :hwlabel:`STANDBY/ON` the unit.
-  Hold :hwlabel:`SHIFT` button and :hwlabel:`PLAY/PAUSE` button at the left deck while switching on the unit :hwlabel:`STANDBY/ON`.
-  Now *Utility-Mode* is activated.
-  For saving and exiting *Utility-Mode*, switch off the unit again :hwlabel:`STANDBY/ON`.

Setting for usage of Serato DJ
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

To use the DDJ-SX2 with Mixxx, the controller must be configured for the usage of Serato DJ. You can check/change this setting by pressing the :hwlabel:`KEY LOCK` button at the left deck.

-  :hwlabel:`KEY LOCK` button off: Controller is configured for using Serato DJ (default).
-  :hwlabel:`KEY LOCK` button on (lit): Controller is configured for using different DJ-software.
