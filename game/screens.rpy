################################################################################
## Initialization
################################################################################

init offset = -1


################################################################################
## Styles
################################################################################

style default:
    properties gui.text_properties()
    language gui.language

style input:
    properties gui.text_properties("input", accent=True)
    adjust_spacing False

style hyperlink_text:
    properties gui.text_properties("hyperlink", accent=True)
    hover_underline True

style gui_text:
    properties gui.text_properties("interface")


style button:
    properties gui.button_properties("button")

style button_text is gui_text:
    properties gui.text_properties("button")
    yalign 0.5


style label_text is gui_text:
    properties gui.text_properties("label", accent=True)

style prompt_text is gui_text:
    properties gui.text_properties("prompt")


style bar:
    ysize gui.bar_size
    left_bar Frame("gui/bar/left.png", gui.bar_borders, tile=gui.bar_tile)
    right_bar Frame("gui/bar/right.png", gui.bar_borders, tile=gui.bar_tile)

style vbar:
    xsize gui.bar_size
    top_bar Frame("gui/bar/top.png", gui.vbar_borders, tile=gui.bar_tile)
    bottom_bar Frame("gui/bar/bottom.png", gui.vbar_borders, tile=gui.bar_tile)

style scrollbar:
    ysize gui.scrollbar_size
    base_bar Frame("gui/scrollbar/horizontal_[prefix_]bar.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/scrollbar/horizontal_[prefix_]thumb.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)

style vscrollbar:
    xsize gui.scrollbar_size
    base_bar Frame("gui/scrollbar/vertical_[prefix_]bar.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/scrollbar/vertical_[prefix_]thumb.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)

style slider:
    ysize gui.slider_size
    base_bar Frame("gui/slider/horizontal_[prefix_]bar.png", gui.slider_borders, tile=gui.slider_tile)
    thumb "gui/slider/horizontal_[prefix_]thumb.png"

style vslider:
    xsize gui.slider_size
    base_bar Frame("gui/slider/vertical_[prefix_]bar.png", gui.vslider_borders, tile=gui.slider_tile)
    thumb "gui/slider/vertical_[prefix_]thumb.png"


style frame:
    padding gui.frame_borders.padding
    background Frame("gui/frame.png", gui.frame_borders, tile=gui.frame_tile)



################################################################################
## In-game screens
################################################################################


## Say screen ##################################################################
##
## Dialogue fades up from the bottom of the screen: the speaker's name big, what
## they do beside it, the line underneath.
##
## https://www.renpy.org/doc/html/screen_special.html#say

init python:
    # Name → what they are, shown beside the name ("ROSA  THE CAFÉ OWNER").
    def ls_role(who):
        for p in LD.people:
            if who in (p['short'], p['name']):
                return p['title']
        return None

screen say(who, what):

    window:
        id "window"

        if who is not None:
            hbox:
                style "namebox"
                spacing 22
                text who id "who"
                $ role = ls_role(who)
                if role:
                    text role.upper() style "ls_mono" size 16 color LS_DIM yalign 0.78

        text what id "what"

    ## If there's a side image, display it above the text. Do not display on the
    ## phone variant - there's no room.
    if not renpy.variant("small"):
        add SideImage() xalign 0.0 yalign 1.0


## Make the namebox available for styling through the Character object.
init python:
    config.character_id_prefixes.append('namebox')

style window is default
style say_label is default
style say_dialogue is default
style say_thought is say_dialogue

style namebox is default
style namebox_label is say_label


style window:
    xalign 0.5
    xfill True
    yalign 1.0
    ysize 400
    background Frame("gui/d/textbox.png", 0, 0)

style namebox:
    xpos 300
    ypos 100

style say_label:
    font LS_F_HEAD
    size 62
    color LS_PAPER
    outlines ls_fringe(3)
    kerning 1

style say_dialogue:
    font LS_F_BODY
    size 38
    color LS_PAPER
    line_spacing 8
    xpos 300
    xsize 1320
    ypos 196
    outlines [(2, "#0e081660", 0, 1)]
    adjust_spacing False

style say_thought:
    color "#fff4e6c8"


## Input screen ################################################################
##
## https://www.renpy.org/doc/html/screen_special.html#input

screen input(prompt):
    style_prefix "input"

    window:

        vbox:
            xpos 300
            xsize 1320
            ypos 150
            spacing 18

            text prompt style "input_prompt"
            input id "input"
            add Solid(LS_HOT) xsize 520 ysize 2

style input_prompt is default

style input_prompt:
    font LS_F_HEAD
    size 52
    color LS_PAPER
    outlines ls_fringe(3)

style input:
    font LS_F_BODY
    size 44
    color LS_HOT
    xmaximum 1320


## Choice screen ###############################################################
##
## Numbered rows with a hairline underneath; the one you're on gets a pink bar.
## Flirting choices (they start with 💗) get a ♥ tag.
##
## https://www.renpy.org/doc/html/screen_special.html#choice

screen choice(items):
    style_prefix "choice"

    add "gui/d/shade.png" xalign 0.5 yalign 0.42 xysize (1700, 900)
    vbox:
        for n, i in enumerate(items):
            $ flirt = i.caption.startswith(u"💗")
            $ cap = i.caption[1:].strip() if flirt else i.caption
            button:
                action i.action
                hbox:
                    spacing 26
                    text ("%02d" % (n + 1)) style "choice_num"
                    text cap style "choice_button_text" xmaximum (880 if flirt else 1040)
                    if flirt:
                        frame:
                            yalign 0.5
                            padding (10, 2)
                            background Frame("gui/d/outline_pink.png", 4, 4)
                            text "♥ FLIRT" style "ls_mono" size 14 color LS_HOT


style choice_vbox is vbox
style choice_button is button
style choice_button_text is button_text

style choice_vbox:
    xalign 0.5
    yalign 0.4
    xsize 1180
    spacing 4

style choice_button is default:
    xfill True
    padding (30, 20, 30, 20)
    background Solid("#0e081688")
    hover_background Fixed(Solid("#0e0816c0"), Frame("gui/d/row_on.png", 0, 0), Solid(LS_HOT, xsize=4))
    foreground Transform(Solid(LS_LINE), ysize=2, yalign=1.0)
    hover_foreground Transform(Solid(LS_HOT), ysize=2, yalign=1.0)
    activate_sound None

style choice_button_text is default:
    font LS_F_BODY
    size 31
    color "#fff4e6e0"
    hover_color "#ffffff"
    line_spacing 4
    yalign 0.5

style choice_num is default:
    font LS_F_MONO
    size 17
    color LS_DIM
    hover_color LS_HOT
    yalign 0.5
    min_width 36


## Quick Menu screen ###########################################################
##
## A quiet row of links, bottom right.

screen quick_menu():

    ## Ensure this appears on top of other screens.
    zorder 100

    if quick_menu and not any(renpy.get_screen(s) for s in ("city_map", "location", "rank_card", "date_card", "day_card", "result_card", "review_screen", "how_to_play")):

        hbox:
            style_prefix "quick"
            style "quick_menu"

            textbutton _("BACK") action Rollback()
            textbutton _("LOG") action ShowMenu('history')
            textbutton _("AUTO") action Preference("auto-forward", "toggle")
            textbutton _("SKIP") action Skip() alternate Skip(fast=True, confirm=True)
            textbutton _("SAVE") action ShowMenu('save')
            textbutton _("LOAD") action ShowMenu('load')
            textbutton _("⚙") action ShowMenu('preferences')


## This code ensures that the quick_menu screen is displayed in-game, whenever
## the player has not explicitly hidden the interface.
define config.overlay_screens += [ "quick_menu" ]

default quick_menu = True

style quick_menu is hbox
style quick_button is default
style quick_button_text is button_text

style quick_menu:
    xalign 1.0
    xoffset -64
    yalign 1.0
    yoffset -44
    spacing 14

style quick_button:
    padding (8, 6)
    background None

style quick_button_text:
    font LS_F_MONO
    size 15
    kerning 3
    color LS_DIM
    hover_color LS_HOT
    selected_color LS_PAPER
    insensitive_color "#4d4560"


################################################################################
## Main and Game Menu Screens
################################################################################

## Navigation screen ###########################################################
##
## The tabs across the top of the game menu.

screen navigation():

    hbox:
        style_prefix "navigation"
        xalign 0.5
        ypos 72
        spacing 64

        if main_menu:
            textbutton _("NEW GAME") action Start()
        else:
            textbutton _("SAVE") action ShowMenu("save")

        textbutton _("LOAD") action ShowMenu("load")
        textbutton _("SETTINGS") action ShowMenu("preferences")

        if not main_menu:
            textbutton _("LOG") action ShowMenu("history")

        if renpy.variant("pc") or (renpy.variant("web") and not renpy.variant("mobile")):
            textbutton _("HELP") action ShowMenu("help")

        textbutton _("ABOUT") action ShowMenu("about")


style navigation_button is gui_button
style navigation_button_text is gui_button_text

style navigation_button:
    padding (0, 0)
    background None

style navigation_button_text:
    font LS_F_HEAD
    size 46
    kerning 1
    color "#fff4e680"
    hover_color LS_PAPER
    selected_color LS_HOT
    outlines ls_fringe(2)
    selected_outlines LS_GLOW


## Main Menu screen ############################################################
##
## The title over a blurred rooftop at dusk, the menu in one row underneath.
##
## https://www.renpy.org/doc/html/screen_special.html#main-menu

screen main_menu():

    ## This ensures that any other menu screen is replaced.
    tag menu

    $ newest = renpy.newest_slot(r"\d+-\d+|auto-\d+|quick-\d+")

    add gui.main_menu_background
    add Transform("rosa neutral", matrixcolor=BrightnessMatrix(-1.0), alpha=0.85, blur=2) xpos 1440 ypos 420 zoom 0.8
    add Transform("theo neutral", matrixcolor=BrightnessMatrix(-1.0), alpha=0.6, blur=2) xpos 1620 ypos 470 zoom 0.74
    add ls_leak('warm', -240, -240, 1000, 800)
    add ls_leak('pink', 1300, 100, 700, 700)
    add ls_leak('teal', 560, 760, 1000, 560)
    use ls_dust([(300, 640, 0.4), (1210, 420, 0.25), (860, 930, 0.32), (1600, 300, 0.2), (520, 160, 0.28)])

    text "LIFE SIM" style "main_menu_title" xalign 0.5 ypos 150
    text "[[ one year in {color=#ff5aa5}harbor city{/color} ]" style "main_menu_tagline" xalign 0.5 ypos 486

    hbox:
        style_prefix "mm"
        xalign 0.5
        ypos 650
        spacing 72

        textbutton _("NEW GAME") action Start()
        if newest:
            textbutton _("CONTINUE") action FileLoad(newest, slot=True)
        textbutton _("LOAD") action ShowMenu("load")
        textbutton _("SETTINGS") action ShowMenu("preferences")
        if renpy.variant("pc"):
            textbutton _("QUIT") action Quit(confirm=False)

    text "← → CHOOSE  ·  ENTER CONFIRM" style "ls_mono" size 20 color LS_HOT xalign 0.5 ypos 820 outlines LS_GLOW

    text "SUNDAY · APRIL 1 · 7:42 PM" style "ls_mono" size 15 color "#fff4e6a0" xpos 70 ypos 56
    text "v[config.version]" style "ls_mono" size 15 color "#fff4e6a0" xanchor 1.0 xpos 1850 ypos 56
    text "MATURE THEMES · NOTHING EXPLICIT" style "ls_mono" size 15 color "#fff4e6a0" xpos 70 ypos 1024 yanchor 1.0
    hbox:
        xanchor 1.0
        xpos 1856
        ypos 1024
        yanchor 1.0
        spacing 14
        use ls_link("Help", ShowMenu("help"), 15)
        use ls_link("About", ShowMenu("about"), 15)


style main_menu_title:
    font LS_F_HEAD
    size 250
    kerning 6
    color LS_PAPER
    outlines [(0, "#ff3c78a6", -6, 0), (0, "#3ce6ff8c", 6, 0)]

style main_menu_tagline:
    font LS_F_MONO
    size 34
    kerning 2
    color LS_PAPER

style mm_button:
    padding (0, 0)
    background None
    yalign 1.0

style mm_button_text:
    font LS_F_HEAD
    size 68
    kerning 2
    color "#fff4e6c8"
    hover_color LS_HOT
    outlines [(0, "#ff3c7880", -3, 0), (0, "#3ce6ff70", 3, 0)]
    hover_outlines [(10, "#ff5aa520", 0, 0), (4, "#ff5aa540", 0, 0)]


## Game Menu screen ############################################################
##
## Save, load, settings, log, help and about share this: tabs across the top,
## the page in the middle, ways out along the bottom.
##
## https://www.renpy.org/doc/html/screen_special.html#game-menu

screen game_menu(title, scroll=None, yinitial=0.0, spacing=0):

    style_prefix "game_menu"

    add gui.game_menu_background
    add ls_leak('warm', -240, -240, 1000, 700)
    add ls_leak('pink', 1300, 700, 800, 600)

    frame:
        style "game_menu_content_frame"

        if scroll == "viewport":

            viewport:
                yinitial yinitial
                scrollbars "vertical"
                mousewheel True
                draggable True
                pagekeys True

                side_yfill True

                vbox:
                    spacing spacing

                    transclude

        elif scroll == "vpgrid":

            vpgrid:
                cols 1
                yinitial yinitial

                scrollbars "vertical"
                mousewheel True
                draggable True
                pagekeys True

                side_yfill True

                spacing spacing

                transclude

        else:

            transclude

    use navigation

    hbox:
        xpos 64
        ypos 1024
        yanchor 1.0
        use ls_link("◂ Return · Esc", Return(), 15)
    hbox:
        xanchor 1.0
        xpos 1856
        ypos 1024
        yanchor 1.0
        spacing 6
        if not main_menu:
            use ls_link("Title screen", MainMenu(), 15)
            text "·" style "ls_mono" size 15 yalign 0.5
        if renpy.variant("pc"):
            use ls_link("Quit", Quit(confirm=not main_menu), 15)

    if main_menu:
        key "game_menu" action ShowMenu("main_menu")


style game_menu_outer_frame is empty
style game_menu_navigation_frame is empty
style game_menu_content_frame is empty
style game_menu_viewport is gui_viewport
style game_menu_side is gui_side
style game_menu_scrollbar is gui_vscrollbar

style game_menu_label is gui_label
style game_menu_label_text is gui_label_text

style return_button is navigation_button
style return_button_text is navigation_button_text

style game_menu_content_frame:
    xpos 200
    ypos 170
    xsize 1520
    ysize 800

style game_menu_viewport:
    xsize 1500

style game_menu_vscrollbar:
    unscrollable gui.unscrollable

style game_menu_side:
    spacing 15


## About screen ################################################################

screen about():

    tag menu

    use game_menu(_("About"), scroll="viewport"):

        style_prefix "about"

        vbox:
            xsize 1100
            spacing 14
            text "ABOUT" style "ls_mono" size 16 color LS_HOT
            text "[config.name!t]" style "ls_head" size 90 outlines ls_fringe(3)
            text _("VERSION [config.version!t]") style "ls_mono" size 16
            null height 10
            if gui.about:
                text "[gui.about!t]"
            text _("Fonts: Oswald, Space Mono and Inter, under the SIL Open Font License.")
            text _("Phone UI: Ren'Py Phone Skins (Midnight) by Julius Schmidt. Its font, Liberation Sans, is under the SIL Open Font License.")
            text _("Character art: Kai from the \"Gothic Girl\" pack by NekoPix. Elena from Maihi by AR_0. Rosa, Nia and Jordan from the spr sprite packs, and Theo and Marcus from the Slice of Life pack (artist credits to come).")
            text _("Made with {a=https://www.renpy.org/}Ren'Py{/a} [renpy.version_only].\n\n[renpy.license!t]") size 18 color LS_DIM


style about_label is gui_label
style about_label_text is gui_label_text
style about_text is gui_text

style about_text:
    font LS_F_BODY
    size 24
    color LS_PAPER


## Load and Save screens #######################################################
##
## Six slots a page, each a still of where you were, the place, the day, and a note.
##
## https://www.renpy.org/doc/html/screen_special.html#save

init python:
    def ls_save_json(d):
        """What a save slot shows: the place, the day and slot, and a short note."""
        try:
            g = store.gs
            if not g:
                return
            loc = store.ls_view_loc or getattr(store, 'ls_loc', None)
            d['ls_place'] = E.LOCS[loc]['name'] if loc in E.LOCS else 'Harbor City'
            d['ls_when'] = 'Day %d · %s' % (g['day'] + 1, E.SLOT_NAME[E.SLOTS[min(g['slot'], 3)]])
            r = g['romance']
            note = ('♥ dating %s · ' % E.PEOPLE[r['partner']]['short']) if r['partner'] else ''
            d['ls_note'] = note + E.money(g['cash'])
        except Exception:
            pass

    config.save_json_callbacks.append(ls_save_json)


screen save():

    tag menu

    use file_slots(_("Save"))


screen load():

    tag menu

    use file_slots(_("Load"))


screen file_slots(title):

    use game_menu(title):

        fixed:

            text ("PAGE %s · CLICK A SLOT TO %s" % (FileCurrentPage(), "SAVE OVER IT" if title == _("Save") else "LOAD IT")):
                style "ls_mono"
                size 16
                xalign 0.5
                ypos 0

            ## The grid of file slots.
            grid 3 2:
                style_prefix "slot"

                xalign 0.5
                ypos 56
                xspacing 40
                yspacing 26

                for i in range(6):

                    $ slot = i + 1
                    $ used = FileLoadable(slot)

                    button:
                        action FileAction(slot)
                        xysize (480, 340)

                        if used:
                            add FileScreenshot(slot) xysize (480, 270)
                            add Frame("gui/d/outline.png", 4, 4) xysize (480, 270) alpha 0.25
                        else:
                            add Frame("gui/d/dashed.png", 4, 4) xysize (480, 270)
                            text "EMPTY SLOT" style "ls_mono" size 16 xalign 0.5 ypos 125

                        frame:
                            xpos 12
                            ypos 12
                            padding (8, 2)
                            background Solid("#0e0816b0")
                            text ("%02d" % slot) style "ls_mono" size 14 color LS_PAPER kerning 0

                        if used:
                            text ls_q(FileJson(slot, 'ls_place', missing=FileSaveName(slot)) or "Saved").upper():
                                style "ls_head"
                                size 30
                                ypos 280
                                substitute False
                            text ls_q(FileJson(slot, 'ls_when', missing='') or '').upper():
                                style "ls_mono"
                                size 13
                                xalign 1.0
                                ypos 292
                                substitute False
                            text (ls_q(FileJson(slot, 'ls_note', missing='') or '') + "  ·  " + FileTime(slot, format=_("{#file_time}%b %d, %H:%M"))).upper():
                                style "ls_mono"
                                size 13
                                ypos 324
                                substitute False

                        key "save_delete" action FileDelete(slot)

            ## Buttons to access other pages.
            hbox:
                xalign 0.5
                ypos 790
                spacing 22

                use ls_link("<", FilePagePrevious(), 16)
                key "save_page_prev" action FilePagePrevious()

                if config.has_autosave:
                    use ls_link("auto", FilePage("auto"), 16, sel=FileCurrentPage() == _("Automatic saves"))

                if config.has_quicksave:
                    use ls_link("quick", FilePage("quick"), 16, sel=FileCurrentPage() == _("Quick saves"))

                for page in range(1, 10):
                    use ls_link(str(page), FilePage(page), 16, sel=FileCurrentPage() == str(page))

                use ls_link(">", FilePageNext(), 16)
                key "save_page_next" action FilePageNext()


style page_label is gui_label
style page_label_text is gui_label_text
style page_button is gui_button
style page_button_text is gui_button_text

style slot_button is gui_button
style slot_button_text is gui_button_text
style slot_time_text is slot_button_text
style slot_name_text is slot_button_text

style slot_button:
    padding (0, 0)
    background None
    hover_foreground Fixed(Transform(Frame("gui/d/outline_pink.png", 4, 4), xysize=(480, 270)))


## Preferences screen ##########################################################
##
## https://www.renpy.org/doc/html/screen_special.html#preferences

screen preferences():

    tag menu

    use game_menu(_("Preferences"), scroll="viewport"):

        hbox:
            spacing 40

            frame:
                background ls_glass()
                xsize 700
                padding (40, 34)
                vbox:
                    spacing 6
                    if renpy.variant("pc") or renpy.variant("web"):
                        label _("DISPLAY") style "radio_label"
                        textbutton _("Window") action Preference("display", "window") style "radio_button"
                        textbutton _("Fullscreen") action Preference("display", "fullscreen") style "radio_button"
                        null height 18

                    label _("SKIP") style "radio_label"
                    textbutton _("Unseen text") action Preference("skip", "toggle") style "check_button"
                    textbutton _("After choices") action Preference("after choices", "toggle") style "check_button"
                    textbutton _("Transitions") action InvertSelected(Preference("transitions", "toggle")) style "check_button"

            frame:
                background ls_glass()
                xsize 740
                padding (40, 34)
                vbox:
                    style_prefix "slider"
                    spacing 6

                    label _("TEXT SPEED")
                    bar value Preference("text speed")

                    label _("AUTO-FORWARD TIME")
                    bar value Preference("auto-forward time")

                    if config.has_music:
                        label _("MUSIC VOLUME")
                        bar value Preference("music volume")

                    if config.has_sound:
                        label _("SOUND VOLUME")
                        hbox:
                            spacing 20
                            bar value Preference("sound volume")
                            if config.sample_sound:
                                textbutton _("TEST") action Play("sound", config.sample_sound)

                    if config.has_music or config.has_sound or config.has_voice:
                        null height 14
                        textbutton _("Mute all"):
                            action Preference("all mute", "toggle")
                            style "check_button"


style pref_label is gui_label
style pref_label_text is gui_label_text
style pref_vbox is vbox

style radio_label is pref_label
style radio_label_text is pref_label_text
style radio_button is gui_button
style radio_button_text is gui_button_text
style radio_vbox is pref_vbox

style check_label is pref_label
style check_label_text is pref_label_text
style check_button is gui_button
style check_button_text is gui_button_text
style check_vbox is pref_vbox

style slider_label is pref_label
style slider_label_text is pref_label_text
style slider_slider is gui_slider
style slider_button is gui_button
style slider_button_text is gui_button_text
style slider_pref_vbox is pref_vbox

style mute_all_button is check_button
style mute_all_button_text is check_button_text

style pref_label:
    top_margin 10
    bottom_margin 6

style pref_label_text:
    font LS_F_MONO
    size 15
    kerning 3
    color LS_HOT

style pref_vbox:
    xsize 338

style radio_button:
    padding (0, 8)
    background None
    foreground Transform(Text("○", font="DejaVuSans.ttf", size=22, color=LS_DIM), yalign=0.5)
    selected_foreground Transform(Text("●", font="DejaVuSans.ttf", size=22, color=LS_HOT), yalign=0.5)
    left_padding 40

style radio_button_text:
    font LS_F_BODY
    size 27
    color LS_DIM
    hover_color LS_PAPER
    selected_color LS_PAPER

style check_button is radio_button:
    foreground Transform(Text("□", font="DejaVuSans.ttf", size=24, color=LS_DIM), yalign=0.5)
    selected_foreground Transform(Text("■", font="DejaVuSans.ttf", size=24, color=LS_HOT), yalign=0.5)

style check_button_text is radio_button_text

style slider_slider:
    xsize 600

style slider_label:
    top_margin 18
    bottom_margin 8

style slider_bar:
    xsize 600

style slider_button:
    padding (0, 0)
    background None
    yalign 0.5

style slider_button_text:
    font LS_F_MONO
    size 15
    color LS_DIM
    hover_color LS_HOT

style slider_vbox:
    xsize 675


## History screen ##############################################################
##
## The log: everything said, newest at the bottom.
##
## https://www.renpy.org/doc/html/screen_special.html#history

screen history():

    tag menu

    ## Avoid predicting this screen, as it can be very large.
    predict False

    use game_menu(_("History"), scroll=("vpgrid" if gui.history_height else "viewport"), yinitial=1.0, spacing=0):

        style_prefix "history"

        for h in _history_list:

            window:

                ## This lays things out properly if history_height is None.
                has fixed:
                    yfit True

                if h.who:

                    label h.who:
                        style "history_name"
                        substitute False

                $ what = renpy.filter_text_tags(h.what, allow=gui.history_allow_tags)
                text what:
                    substitute False

        if not _history_list:
            text "NOTHING SAID YET" style "ls_mono" size 16 xalign 0.5


## This determines what tags are allowed to be displayed on the history screen.

define gui.history_allow_tags = { "alt", "noalt", "rt", "rb", "art" }


style history_window is empty

style history_name is gui_label
style history_name_text is gui_label_text
style history_text is gui_text

style history_label is gui_label
style history_label_text is gui_label_text

style history_window:
    xfill True
    padding (0, 16)
    foreground Transform(Solid(LS_LINE), ysize=1, yalign=1.0)

style history_name:
    xpos 60
    xsize 300

style history_name_text:
    font LS_F_HEAD
    size 30
    color LS_PAPER
    outlines ls_fringe(2)
    min_width 300

style history_text:
    xpos 380
    xsize 1040
    font LS_F_BODY
    size 25
    color "#fff4e6d8"
    line_spacing 4

style history_label:
    xfill True

style history_label_text:
    xalign 0.5


## Help screen #################################################################
##
## A screen that gives information about key and mouse bindings. It uses other
## screens (keyboard_help, mouse_help, and gamepad_help) to display the actual
## help.

screen help():

    tag menu

    default device = "keyboard"

    use game_menu(_("Help"), scroll="viewport"):

        style_prefix "help"

        vbox:
            spacing 23

            hbox:

                xalign 0.5
                spacing 30
                textbutton _("KEYBOARD") action SetScreenVariable("device", "keyboard")
                textbutton _("MOUSE") action SetScreenVariable("device", "mouse")

                if GamepadExists():
                    textbutton _("GAMEPAD") action SetScreenVariable("device", "gamepad")

            if device == "keyboard":
                use keyboard_help
            elif device == "mouse":
                use mouse_help
            elif device == "gamepad":
                use gamepad_help


screen keyboard_help():

    hbox:
        label _("Enter")
        text _("Advances dialogue and activates the interface.")

    hbox:
        label _("Space")
        text _("Advances dialogue without selecting choices.")

    hbox:
        label _("Arrow Keys")
        text _("Navigate the interface.")

    hbox:
        label _("Escape")
        text _("Accesses the game menu.")

    hbox:
        label _("Ctrl")
        text _("Skips dialogue while held down.")

    hbox:
        label _("Tab")
        text _("Toggles dialogue skipping.")

    hbox:
        label _("Page Up")
        text _("Rolls back to earlier dialogue.")

    hbox:
        label _("Page Down")
        text _("Rolls forward to later dialogue.")

    hbox:
        label "H"
        text _("Hides the user interface.")

    hbox:
        label "S"
        text _("Takes a screenshot.")

    hbox:
        label "V"
        text _("Toggles assistive {a=https://www.renpy.org/l/voicing}self-voicing{/a}.")

    hbox:
        label "Shift+A"
        text _("Opens the accessibility menu.")


screen mouse_help():

    hbox:
        label _("Left Click")
        text _("Advances dialogue and activates the interface.")

    hbox:
        label _("Middle Click")
        text _("Hides the user interface.")

    hbox:
        label _("Right Click")
        text _("Accesses the game menu.")

    hbox:
        label _("Mouse Wheel Up")
        text _("Rolls back to earlier dialogue.")

    hbox:
        label _("Mouse Wheel Down")
        text _("Rolls forward to later dialogue.")


screen gamepad_help():

    hbox:
        label _("Right Trigger\nA/Bottom Button")
        text _("Advances dialogue and activates the interface.")

    hbox:
        label _("Left Trigger\nLeft Shoulder")
        text _("Rolls back to earlier dialogue.")

    hbox:
        label _("Right Shoulder")
        text _("Rolls forward to later dialogue.")

    hbox:
        label _("D-Pad, Sticks")
        text _("Navigate the interface.")

    hbox:
        label _("Start, Guide, B/Right Button")
        text _("Accesses the game menu.")

    hbox:
        label _("Y/Top Button")
        text _("Hides the user interface.")

    textbutton _("Calibrate") action GamepadCalibrate()


style help_button is gui_button
style help_button_text is gui_button_text
style help_label is gui_label
style help_label_text is gui_label_text
style help_text is gui_text

style help_button:
    padding (0, 6)
    background None
    xmargin 12

style help_button_text:
    font LS_F_MONO
    size 16
    kerning 3
    color LS_DIM
    hover_color LS_PAPER
    selected_color LS_HOT

style help_label:
    xsize 420
    right_padding 40

style help_label_text:
    font LS_F_MONO
    size 16
    kerning 2
    color LS_HOT
    xalign 1.0
    textalign 1.0
    yalign 0.5

style help_text:
    font LS_F_BODY
    size 25
    color LS_PAPER



################################################################################
## Additional screens
################################################################################


## Confirm screen ##############################################################
##
## Asks a yes-or-no question.
##
## https://www.renpy.org/doc/html/screen_special.html#confirm

screen confirm(message, yes_action, no_action):

    ## Ensure other screens do not get input while this screen is displayed.
    modal True

    zorder 200

    style_prefix "confirm"

    add Solid("#0e0816b8")

    frame:
        at ls_pop

        vbox:
            xalign .5
            yalign .5
            spacing 40

            text "ARE YOU SURE?" style "ls_mono" size 16 color LS_HOT xalign 0.5
            label _(message):
                style "confirm_prompt"
                xalign 0.5

            hbox:
                xalign 0.5
                spacing 40

                use ls_obutton(_("Yes"), yes_action, primary=True, size=30)
                use ls_obutton(_("No"), no_action, size=30)

    ## Right-click and escape answer "no".
    key "game_menu" action no_action


style confirm_frame is gui_frame
style confirm_prompt is gui_prompt
style confirm_prompt_text is gui_prompt_text
style confirm_button is gui_medium_button
style confirm_button_text is gui_medium_button_text

style confirm_frame:
    background Frame("gui/d/glass_dark.png", 8, 8)
    padding (70, 50)
    xalign .5
    yalign .5
    xmaximum 1100

style confirm_prompt_text:
    font LS_F_BODY
    size 30
    color LS_PAPER
    textalign 0.5
    layout "subtitle"


## Skip indicator screen #######################################################

screen skip_indicator():

    zorder 100
    style_prefix "skip"

    frame:

        hbox:
            spacing 9

            text _("SKIPPING")

            text "▸" at delayed_blink(0.0, 1.0) style "skip_triangle"
            text "▸" at delayed_blink(0.2, 1.0) style "skip_triangle"
            text "▸" at delayed_blink(0.4, 1.0) style "skip_triangle"


## This transform is used to blink the arrows one after another.
transform delayed_blink(delay, cycle):
    alpha .5

    pause delay

    block:
        linear .2 alpha 1.0
        pause .2
        linear .2 alpha 0.5
        pause (cycle - .4)
        repeat


style skip_frame is empty
style skip_text is gui_text
style skip_triangle is skip_text

style skip_frame:
    xpos 64
    ypos 56
    background Frame("gui/d/glass_dark.png", 8, 8)
    padding (20, 10)

style skip_text:
    font LS_F_MONO
    size 15
    kerning 3
    color LS_HOT

style skip_triangle:
    ## We have to use a font that has the BLACK RIGHT-POINTING SMALL TRIANGLE
    ## glyph in it.
    font "DejaVuSans.ttf"


## Notify screen ###############################################################
##
## Short messages ("Saved", errors from the game) in the top left.

screen notify(message):

    zorder 100
    style_prefix "notify"

    frame at notify_appear:
        text "[message!tq]"

    timer 3.25 action Hide('notify')


transform notify_appear:
    on show:
        alpha 0
        linear .25 alpha 1.0
    on hide:
        linear .5 alpha 0.0


style notify_frame is empty
style notify_text is gui_text

style notify_frame:
    xalign 0.5
    ypos 190
    background Frame("gui/d/glass_dark.png", 8, 8)
    foreground Transform(Solid(LS_HOT), xsize=4)
    padding (28, 14)

style notify_text:
    font LS_F_BODY
    size 24
    color LS_PAPER

## NVL screen ##################################################################
##
## This screen is used for NVL-mode dialogue and menus.
##
## https://www.renpy.org/doc/html/screen_special.html#nvl


screen nvl(dialogue, items=None):

    window:
        style "nvl_window"

        has vbox:
            spacing gui.nvl_spacing

        ## Displays dialogue in either a vpgrid or the vbox.
        if gui.nvl_height:

            vpgrid:
                cols 1
                yinitial 1.0

                use nvl_dialogue(dialogue)

        else:

            use nvl_dialogue(dialogue)

        ## Displays the menu, if given. The menu may be displayed incorrectly if
        ## config.narrator_menu is set to True.
        for i in items:

            textbutton i.caption:
                action i.action
                style "nvl_button"

    add SideImage() xalign 0.0 yalign 1.0


screen nvl_dialogue(dialogue):

    for d in dialogue:

        window:
            id d.window_id

            fixed:
                yfit gui.nvl_height is None

                if d.who is not None:

                    text d.who:
                        id d.who_id

                text d.what:
                    id d.what_id


## This controls the maximum number of NVL-mode entries that can be displayed at
## once.
define config.nvl_list_length = gui.nvl_list_length

style nvl_window is default
style nvl_entry is default

style nvl_label is say_label
style nvl_dialogue is say_dialogue

style nvl_button is button
style nvl_button_text is button_text

style nvl_window:
    xfill True
    yfill True

    background "gui/nvl.png"
    padding gui.nvl_borders.padding

style nvl_entry:
    xfill True
    ysize gui.nvl_height

style nvl_label:
    xpos gui.nvl_name_xpos
    xanchor gui.nvl_name_xalign
    ypos gui.nvl_name_ypos
    yanchor 0.0
    xsize gui.nvl_name_width
    min_width gui.nvl_name_width
    textalign gui.nvl_name_xalign

style nvl_dialogue:
    xpos gui.nvl_text_xpos
    xanchor gui.nvl_text_xalign
    ypos gui.nvl_text_ypos
    xsize gui.nvl_text_width
    min_width gui.nvl_text_width
    textalign gui.nvl_text_xalign
    layout ("subtitle" if gui.nvl_text_xalign else "tex")

style nvl_thought:
    xpos gui.nvl_thought_xpos
    xanchor gui.nvl_thought_xalign
    ypos gui.nvl_thought_ypos
    xsize gui.nvl_thought_width
    min_width gui.nvl_thought_width
    textalign gui.nvl_thought_xalign
    layout ("subtitle" if gui.nvl_text_xalign else "tex")

style nvl_button:
    properties gui.button_properties("nvl_button")
    xpos gui.nvl_button_xpos
    xanchor gui.nvl_button_xalign

style nvl_button_text:
    properties gui.text_properties("nvl_button")


## Bubble screen ###############################################################
##
## The bubble screen is used to display dialogue to the player when using speech
## bubbles. The bubble screen takes the same parameters as the say screen, must
## create a displayable with the id of "what", and can create displayables with
## the "namebox", "who", and "window" ids.
##
## https://www.renpy.org/doc/html/bubble.html#bubble-screen

screen bubble(who, what):
    style_prefix "bubble"

    window:
        id "window"

        if who is not None:

            window:
                id "namebox"
                style "bubble_namebox"

                text who:
                    id "who"

        text what:
            id "what"

        default ctc = None
        showif ctc:
            add ctc

style bubble_window is empty
style bubble_namebox is empty
style bubble_who is default
style bubble_what is default

style bubble_window:
    xpadding 30
    top_padding 5
    bottom_padding 5

style bubble_namebox:
    xalign 0.5

style bubble_who:
    xalign 0.5
    textalign 0.5
    color "#000"

style bubble_what:
    align (0.5, 0.5)
    text_align 0.5
    layout "subtitle"
    color "#000"

define bubble.frame = Frame("gui/bubble.png", 55, 55, 55, 95)
define bubble.thoughtframe = Frame("gui/thoughtbubble.png", 55, 55, 55, 55)

define bubble.properties = {
    "bottom_left" : {
        "window_background" : Transform(bubble.frame, xzoom=1, yzoom=1),
        "window_bottom_padding" : 27,
    },

    "bottom_right" : {
        "window_background" : Transform(bubble.frame, xzoom=-1, yzoom=1),
        "window_bottom_padding" : 27,
    },

    "top_left" : {
        "window_background" : Transform(bubble.frame, xzoom=1, yzoom=-1),
        "window_top_padding" : 27,
    },

    "top_right" : {
        "window_background" : Transform(bubble.frame, xzoom=-1, yzoom=-1),
        "window_top_padding" : 27,
    },

    "thought" : {
        "window_background" : bubble.thoughtframe,
    }
}

define bubble.expand_area = {
    "bottom_left" : (0, 0, 0, 22),
    "bottom_right" : (0, 0, 0, 22),
    "top_left" : (0, 22, 0, 0),
    "top_right" : (0, 22, 0, 0),
    "thought" : (0, 0, 0, 0),
}



################################################################################
## Mobile Variants
################################################################################

style pref_vbox:
    variant "medium"
    xsize 675

## Since a mouse may not be present, we replace the quick menu with a version
## that uses fewer and bigger buttons that are easier to touch.
screen quick_menu():
    variant "touch"

    zorder 100

    if quick_menu and not any(renpy.get_screen(s) for s in ("city_map", "location", "rank_card", "date_card", "day_card", "result_card", "review_screen", "how_to_play")):

        hbox:
            style "quick_menu"
            style_prefix "quick"

            textbutton _("Back") action Rollback()
            textbutton _("Skip") action Skip() alternate Skip(fast=True, confirm=True)
            textbutton _("Auto") action Preference("auto-forward", "toggle")
            textbutton _("Menu") action ShowMenu()


style window:
    variant "small"
    background "gui/phone/textbox.png"

style radio_button:
    variant "small"
    foreground "gui/phone/button/radio_[prefix_]foreground.png"

style check_button:
    variant "small"
    foreground "gui/phone/button/check_[prefix_]foreground.png"

style nvl_window:
    variant "small"
    background "gui/phone/nvl.png"

style main_menu_frame:
    variant "small"
    background "gui/phone/overlay/main_menu.png"

style game_menu_outer_frame:
    variant "small"
    background "gui/phone/overlay/game_menu.png"

style game_menu_navigation_frame:
    variant "small"
    xsize 510

style game_menu_content_frame:
    variant "small"
    top_margin 0

style game_menu_viewport:
    variant "small"
    xsize 1305

style pref_vbox:
    variant "small"
    xsize 600

style bar:
    variant "small"
    ysize gui.bar_size
    left_bar Frame("gui/phone/bar/left.png", gui.bar_borders, tile=gui.bar_tile)
    right_bar Frame("gui/phone/bar/right.png", gui.bar_borders, tile=gui.bar_tile)

style vbar:
    variant "small"
    xsize gui.bar_size
    top_bar Frame("gui/phone/bar/top.png", gui.vbar_borders, tile=gui.bar_tile)
    bottom_bar Frame("gui/phone/bar/bottom.png", gui.vbar_borders, tile=gui.bar_tile)

style scrollbar:
    variant "small"
    ysize gui.scrollbar_size
    base_bar Frame("gui/phone/scrollbar/horizontal_[prefix_]bar.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/phone/scrollbar/horizontal_[prefix_]thumb.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)

style vscrollbar:
    variant "small"
    xsize gui.scrollbar_size
    base_bar Frame("gui/phone/scrollbar/vertical_[prefix_]bar.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/phone/scrollbar/vertical_[prefix_]thumb.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)

style slider:
    variant "small"
    ysize gui.slider_size
    base_bar Frame("gui/phone/slider/horizontal_[prefix_]bar.png", gui.slider_borders, tile=gui.slider_tile)
    thumb "gui/phone/slider/horizontal_[prefix_]thumb.png"

style vslider:
    variant "small"
    xsize gui.slider_size
    base_bar Frame("gui/phone/slider/vertical_[prefix_]bar.png", gui.vslider_borders, tile=gui.slider_tile)
    thumb "gui/phone/slider/vertical_[prefix_]thumb.png"

style slider_vbox:
    variant "small"
    xsize None

style slider_slider:
    variant "small"
    xsize 900
