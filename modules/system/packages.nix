{ pkgs, ... }: {
    programs.firefox.enable = true;
    programs.zsh.enable = true;
    programs.noctalia.enable = true;
    programs.umbriel = {
      enable = true;
      package = pkgs.umbriel;
    };
    environment.systemPackages = with pkgs; [
      wget gcc git curl pciutils lm_sensors
      xwayland-satellite nil rust-analyzer
      alejandra rustfmt cargo clippy
    ];
  }
