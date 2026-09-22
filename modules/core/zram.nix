{ ... }: {
    zramSwap = {
      enable = true;
      algorithm = "zstd";
      memoryPercent = 50;
    };
    services.power-profiles-daemon.enable = true;
    services.upower.enable = true;
  }
