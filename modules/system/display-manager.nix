{ ... }: {
    services.displayManager.ly = {
      enable = true;
      x11Support = false;
      settings = {
        tty = 1;
        save = true;
        load = true;
        animate = false;
        hide_borders = true;
        clock = "%c";
        bigclock = true;
        hide_f1_commands = true;
      };
    };
  }
