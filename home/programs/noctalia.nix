{ ... }: {
  home.file = {
    ".local/state/noctalia/state.toml".text = ''
      [security_migrations]
      calendar_credentials_v1 = true

      [theme_templates]
      applied_builtin_ids = "btop cava kitty umbriel"
    '';

    ".local/state/noctalia/settings.toml".text = ''
      config_version = 14

      [audio]
      enable_overdrive = true

      [bar.default]
      end = [ "network", "volume" ]
      font_family = "GoMono Nerd Font"
      margin_edge = 4
      margin_ends = 400
      position = "bottom"
      radius = 0
      shadow = false
      start = [ "launcher", "workspaces" ]
      thickness = 22

      [control_center]
      width = 660

      [desktop_widgets]
      enabled = false

      [lockscreen_widgets]
      schema_version = 2
      widget_order = [ "lockscreen-login-box@eDP-1" ]

      [lockscreen_widgets.grid]
      cell_size = 16
      major_interval = 4
      visible = true

      [lockscreen_widgets.widget."lockscreen-login-box@eDP-1"]
      box_height = 196.0
      box_width = 810.0
      cx = 683.0
      cy = 586.0
      output = "eDP-1"
      placement_height = 768.0
      placement_width = 1366.0
      rotation = 0.0
      type = "login_box"

      [lockscreen_widgets.widget."lockscreen-login-box@eDP-1".settings]
      background_color = "surface_variant"
      background_opacity = 0.88
      background_radius = 12.0
      center_password_text = false
      input_opacity = 1.0
      input_radius = 6.0
      layout = "regular"
      show_caps_lock = true
      show_keyboard_layout = true
      show_login_button = true
      show_media = true
      show_session_buttons = true
      show_unlock_hint = true
      show_weather = true

      [shell]
      corner_radius_scale = 0.0
      font_family = "GoMono Nerd Font"

      [shell.launcher]
      categories = false
      show_app_origin_indicator = false
      show_icons = false

      [shell.panel]
      control_center_placement = "floating"
      control_center_position = "bottom_center"
      open_near_click_control_center = true
      open_near_click_launcher = true
      session_placement = "floating"
      session_position = "bottom_center"

      [shell.session]
      grid = true
      grid_columns = 2

      [[shell.session.actions]]
      action = "lock"
      countdown_seconds = 0.0
      enabled = true
      shortcut = "1"
      variant = "default"

      [[shell.session.actions]]
      action = "logout"
      countdown_seconds = 0.0
      enabled = true
      shortcut = "2"
      variant = "default"

      [[shell.session.actions]]
      action = "lock_and_suspend"
      countdown_seconds = 0.0
      enabled = false
      shortcut = "3"
      variant = "default"

      [[shell.session.actions]]
      action = "reboot"
      countdown_seconds = 0.0
      enabled = true
      shortcut = "4"
      variant = "default"

      [[shell.session.actions]]
      action = "shutdown"
      countdown_seconds = 0.0
      enabled = true
      shortcut = "5"
      variant = "destructive"

      [shell.window_switcher]
      mru = true

      [theme]
      community_palette = "Tokyo Night Moon"
      mode = "dark"
      source = "wallpaper"
      wallpaper_scheme = "m3-content"

      [theme.templates]
      builtin_ids = [ "btop", "cava", "kitty", "umbriel" ]

      [wallpaper]
      directory = "~/backgrounds"

      [wallpaper.default]
      path = "/home/anth/backgrounds/a_beach_with_trees_on_the_side.jpg"

      [wallpaper.last]
      path = "/home/anth/backgrounds/a_beach_with_trees_on_the_side.jpg"

      [wallpaper.monitors.eDP-1]
      path = "/home/anth/backgrounds/a_beach_with_trees_on_the_side.jpg"

      [widget.brightness]
      show_label = false

      [widget.clock]
      format = "{:%a, %d %H:%M}"

      [widget.launcher]
      custom_image = "/home/anth/backgrounds/nix-snowflake-white.svg"

      [widget.network]
      show_label = false

      [widget.volume]
      show_label = false

      [widget.workspaces]
      style = "minimal"
    '';
  };
}

