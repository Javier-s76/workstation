import os
import subprocess
from collections.abc import Callable

import libqtile.resources
from libqtile import bar, hook, layout, qtile
from libqtile.backend.wayland import InputConfig
from libqtile.config import Click, Drag, Group, Key, Match, Output, Screen
from libqtile.lazy import lazy
from libqtile.utils import guess_terminal
from qtile_extras import widget as extra_widget
from qtile_extras.widget.decorations import PowerLineDecoration

from themes import THEMES

mod = "mod4"
terminal = guess_terminal()

os.environ["MOZ_ENABLE_WAYLAND"] = "1"
os.environ["QT_QPA_PLATFORM"] = "wayland"
os.environ["SDL_VIDEODRIVER"] = "wayland"
os.environ["NIXOS_OZONE_WL"] = "1"  # Para apps Electron/Chromium


@hook.subscribe.startup_once
def autostart():
    cache_file = os.path.expanduser("~/.cache/current_wallpaper")
    if os.path.exists(cache_file):
        with open(cache_file, "r") as f:
            wallpaper = f.read().strip()
        if wallpaper:
            subprocess.Popen(["swaybg", "-i", wallpaper, "-m", "fill"])


def load_theme() -> dict:
    theme_file = os.path.expanduser("~/.cache/current_theme")
    theme_name = "nord"  # DEFAULT
    if os.path.exists(theme_file):
        with open(theme_file, "r") as f:
            saved = f.read().strip()
            if saved in THEMES:
                theme_name = saved
    return THEMES[theme_name]


nord = load_theme()
wl_input_rules = {
    "type:touchpad": InputConfig(
        tap=True,
        natural_scroll=True,
        dwt=True,
    ),
}

tags = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X"]

stroke_color = nord["polar3"]


def powerline(direction: str) -> dict:
    """Create powerline decoration scaled for 1366x768."""
    return {
        "decorations": [
            PowerLineDecoration(
                path=direction,
                stroke_weight=2,
                stroke_colour=stroke_color,
                use_widget_background=True,
            )
        ]
    }


def search() -> None:
    qtile.spawn("fuzzel")


keys = [
    Key(
        [],
        "XF86AudioRaiseVolume",
        lazy.spawn("wpctl set-volume -l 1.0 @DEFAULT_AUDIO_SINK@ 5%+"),
        desc="Subir volumen",
    ),
    Key(
        [],
        "XF86AudioLowerVolume",
        lazy.spawn("wpctl set-volume @DEFAULT_AUDIO_SINK@ 5%-"),
        desc="Bajar volumen",
    ),
    Key(
        [],
        "XF86AudioMute",
        lazy.spawn("wpctl set-mute @DEFAULT_AUDIO_SINK@ toggle"),
        desc="Silenciar audio",
    ),
    Key(
        [],
        "XF86AudioMicMute",
        lazy.spawn("wpctl set-mute @DEFAULT_AUDIO_SOURCE@ toggle"),
        desc="Silenciar micrófono",
    ),
    Key(
        [],
        "XF86MonBrightnessUp",
        lazy.spawn("brightnessctl set +5%"),
        desc="Subir brillo 5%",
    ),
    Key(
        [],
        "XF86MonBrightnessDown",
        lazy.spawn("brightnessctl set 5%-"),
        desc="Bajar brillo 5%",
    ),
    Key([mod], "d", lazy.spawn("fuzzel"), desc="Launcher"),
    Key([mod], "p", lazy.spawn("/home/anth/.local/bin/wallpaper"), desc="Wallpaper"),
    Key(
        [mod, "shift"],
        "t",
        lazy.spawn("/home/anth/.local/bin/theme-selector"),
        desc="Change Theme",
    ),
    Key([mod], "h", lazy.layout.left(), desc="Move focus to left"),
    Key([mod], "l", lazy.layout.right(), desc="Move focus to right"),
    Key([mod], "j", lazy.layout.down(), desc="Move focus down"),
    Key([mod], "k", lazy.layout.up(), desc="Move focus up"),
    Key([mod, "control"], "h", lazy.layout.grow_left(), desc="Grow window to the left"),
    Key(
        [mod, "control"], "l", lazy.layout.grow_right(), desc="Grow window to the right"
    ),
    Key([mod, "control"], "j", lazy.layout.grow_down(), desc="Grow window down"),
    Key([mod, "control"], "k", lazy.layout.grow_up(), desc="Grow window up"),
    Key([mod], "n", lazy.layout.normalize(), desc="Reset all window sizes"),
    Key([mod], "space", lazy.layout.next(), desc="Move window focus to other window"),
    Key(
        [mod, "shift"], "h", lazy.layout.shuffle_left(), desc="Move window to the left"
    ),
    Key(
        [mod, "shift"],
        "l",
        lazy.layout.shuffle_right(),
        desc="Move window to the right",
    ),
    Key([mod, "shift"], "j", lazy.layout.shuffle_down(), desc="Move window down"),
    Key([mod, "shift"], "k", lazy.layout.shuffle_up(), desc="Move window up"),
    Key([mod, "control"], "h", lazy.layout.grow_left(), desc="Grow window to the left"),
    Key(
        [mod, "control"], "l", lazy.layout.grow_right(), desc="Grow window to the right"
    ),
    Key([mod, "control"], "j", lazy.layout.grow_down(), desc="Grow window down"),
    Key([mod, "control"], "k", lazy.layout.grow_up(), desc="Grow window up"),
    Key([mod], "n", lazy.layout.normalize(), desc="Reset all window sizes"),
    Key(
        [mod, "shift"],
        "Return",
        lazy.layout.toggle_split(),
        desc="Toggle between split and unsplit sides of stack",
    ),
    Key([mod], "Return", lazy.spawn(terminal), desc="Launch terminal"),
    Key([mod], "Tab", lazy.next_layout(), desc="Toggle between layouts"),
    Key([mod], "w", lazy.window.kill(), desc="Kill focused window"),
    Key(
        [mod],
        "f",
        lazy.window.toggle_fullscreen(),
        desc="Toggle fullscreen on the focused window",
    ),
    Key(
        [mod],
        "t",
        lazy.window.toggle_floating(),
        desc="Toggle floating on the focused window",
    ),
    Key([mod, "control"], "r", lazy.reload_config(), desc="Reload the config"),
    Key([mod, "control"], "q", lazy.shutdown(), desc="Shutdown Qtile"),
    Key([mod], "r", lazy.spawncmd(), desc="Spawn a command using a prompt widget"),
]

for vt in range(1, 8):
    keys.append(
        Key(
            ["control", "mod1"],
            f"f{vt}",
            lazy.core.change_vt(vt).when(func=lambda: qtile.core.name == "wayland"),
            desc=f"Switch to VT{vt}",
        )
    )

groups = [Group(name) for name in tags]

for i, group in enumerate(groups, start=1):
    key_num = "0" if i == 10 else str(i)
    keys.extend(
        [
            Key([mod], key_num, lazy.group[group.name].toscreen()),
            Key([mod, "shift"], key_num, lazy.window.togroup(group.name)),
        ]
    )
layout_theme = {
    "border_width": 2,
    "margin": 6,
    "border_focus": nord["frost1"],
    "border_normal": nord["polar1"],
}

layouts = [
    # layout.Scroll(
    #     **mode.current,
    #     add_at_focus=False,
    # ),
    layout.MonadTall(**layout_theme),
    layout.Max(**layout_theme),
]

widget_defaults = dict(
    font="JetBrainsMono Nerd Font",
    fontsize=11,
    padding=2,
)
extension_defaults = widget_defaults.copy()


def create_widget_list() -> list:
    """Create and return the widget list tuned for 1366x768."""
    widgets = [
        # Logo NixOS (\uf313)
        extra_widget.TextBox(
            text=" \uf313 ",
            background=stroke_color,
            foreground=nord["frost1"],
            fontsize=15,
            padding=4,
            mouse_callbacks={
                "Button1": lambda: qtile.spawn("xdg-open https://nixos.org")
            },
            **powerline("forward_slash"),
        ),
        extra_widget.GroupBox(
            background=nord["polar0"],
            highlight_method="text",
            borderwidth=2,
            rounded=True,
            fontsize=11,
            foreground=nord["snow2"],
            highlight_color=nord["polar1"],
            active=nord["aurora4"],
            inactive=nord["polar3"],
            this_current_screen_border=nord["frost1"],
            this_screen_border=nord["frost2"],
            other_current_screen_border=nord["frost3"],
            other_screen_border=nord["polar2"],
            urgent_alert_method="text",
            urgent_border=nord["aurora0"],
            padding_x=4,
            margin_x=1,
            disable_drag=True,
            **powerline("back_slash"),
        ),
        extra_widget.CurrentLayout(
            background=nord["polar0"],
            foreground=nord["frost1"],
            scale=0.65,
            padding=4,
            **powerline("back_slash"),
        ),
        # Lupa (\uf002)
        extra_widget.TextBox(
            text=" \uf002 Search",
            fontsize=12,
            background=stroke_color,
            foreground=nord["aurora4"],
            mouse_callbacks={"Button1": search},
            **powerline("rounded_left"),
        ),
        extra_widget.WindowName(
            background=nord["polar0"],
            foreground=nord["snow0"],
            format=" {name} ",
            empty_group_string=" desktop",
            max_chars=32,
        ),
        extra_widget.Spacer(background=nord["polar0"], **powerline("rounded_right")),
        # extra_widget.Mpd2(
        #    foreground=nord["snow2"],
        #    background=stroke_color,
        #    status_format="{play_status} {artist} - {title}",
        #    play_states={"pause": "\uf04c", "play": "\uf04b", "stop": "\uf04d"},
        #    max_chars=22,
        #    idle_format="",
        #    **powerline("forward_slash"),
        # ),
        extra_widget.Mpris2(
            objname=None,
            foreground=nord["snow2"],
            background=stroke_color,
            format="{xesam:artist} - {xesam:title}",
            playing_text="\uf04b {track}",
            paused_text="\uf04c {track}",
            max_chars=22,
            no_metadata_text="",
            **powerline("forward_slash"),
        ),
        # Icono CPU (\uf4bc)
        extra_widget.TextBox(
            text=" \uf4bc ",
            fontsize=13,
            background=nord["polar0"],
            foreground=nord["frost1"],
        ),
        extra_widget.CPU(
            background=nord["polar0"],
            foreground=nord["snow1"],
            format="{load_percent:2.0f}% ",
            **powerline("forward_slash"),
        ),
        # Icono RAM (\uefc5)
        extra_widget.TextBox(
            text=" \uefc5 ",
            fontsize=13,
            background=nord["polar0"],
            foreground=nord["frost1"],
        ),
        extra_widget.Memory(
            format="{MemPercent:2.0f}% ",
            background=nord["polar0"],
            foreground=nord["snow1"],
            **powerline("forward_slash"),
        ),
    ]

    # Detección flexible de batería (BAT0 o BAT1)
    bat_name = next(
        (b for b in ("BAT0", "BAT1") if os.path.exists(f"/sys/class/power_supply/{b}")),
        None,
    )
    if bat_name:
        widgets.append(
            extra_widget.Battery(
                battery=bat_name,
                background=nord["polar0"],
                foreground=nord["frost1"],
                charge_char="\uf0e7",
                discharge_char="\uf242",
                empty_char="\uf244",
                full_char="\uf240",
                format=" {char} {percent:2.0%} ",
                update_interval=30,
                **powerline("forward_slash"),
            )
        )

    widgets.extend(
        [
            # Icono Volumen (\uf028)
            extra_widget.TextBox(
                text=" \uf028 ",
                fontsize=12,
                background=nord["polar0"],
                foreground=nord["frost1"],
            ),
            extra_widget.PulseVolume(
                fmt="{} ",
                background=nord["polar0"],
                foreground=nord["snow1"],
                **powerline("forward_slash"),
            ),
            # Icono Teclado (\uf11c)
            extra_widget.TextBox(
                text=" \uf11c ",
                fontsize=13,
                background=nord["polar0"],
                foreground=nord["frost1"],
            ),
            extra_widget.KeyboardLayout(
                fmt="{} ",
                background=nord["polar0"],
                foreground=nord["snow1"],
                configured_keyboards=["us", "latam", "us dvp", "ge"],
                display_map={
                    "us": "US",
                    "latam": "LATAM",
                    "us dvp": "DVP",
                    "ge": "GE",
                },
                **powerline("back_slash"),
            ),
            # Icono Reloj (\uf017)
            extra_widget.TextBox(
                text=" \uf017 ",
                fontsize=12,
                background=stroke_color,
                foreground=nord["snow2"],
            ),
            extra_widget.Clock(
                format="%I:%M %p ",
                background=stroke_color,
                foreground=nord["snow2"],
            ),
        ]
    )
    return widgets


logo = os.path.join(os.path.dirname(libqtile.resources.__file__), "logo.png")

screens = [
    Screen(
        top=bar.Bar(
            create_widget_list(),
            22,
            background=nord["polar0"],
        ),
        wallpaper=logo,
        wallpaper_mode="center",
    ),
]
fake_screens: list[Screen] | None = None
generate_screens: Callable[[list[Output]], list[Screen]] | None = None
mouse = [
    Drag(
        [mod],
        "Button1",
        lazy.window.set_position_floating(),
        start=lazy.window.get_position(),
    ),
    Drag(
        [mod], "Button3", lazy.window.set_size_floating(), start=lazy.window.get_size()
    ),
    Click([mod], "Button2", lazy.window.bring_to_front()),
]
dgroups_key_binder = None
dgroups_app_rules = []
follow_mouse_focus = True
bring_front_click = False
floats_kept_above = True
cursor_warp = False
floating_layout = layout.Floating(
    **layout_theme,
    float_rules=[
        *layout.Floating.default_float_rules,
        Match(wm_class="confirmreset"),
        Match(wm_class="makebranch"),
        Match(wm_class="maketag"),
        Match(wm_class="ssh-askpass"),
        Match(title="branchdialog"),
        Match(title="pinentry"),
    ],
)
auto_fullscreen = True
focus_on_window_activation = "smart"
focus_previous_on_window_remove = False
reconfigure_screens = True
screen_change_debounce_timeout = 1
auto_minimize = True
wl_xcursor_theme = None
wl_xcursor_size = 20
idle_timers = []
idle_inhibitors = []
wmname = "LG3D"
