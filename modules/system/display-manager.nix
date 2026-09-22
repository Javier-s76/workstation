{ ... }: {
    services.displayManager.ly = {
      enable = true;
      settings = {
        animate = false;
        hide_borders = true;
        clock = "%c";
        bigclock = true;
        hide_f1_commands = true;
      };
    };
  }
