{ pkgs, ... }: {
  programs.firefox.enable = true;
  programs.dconf.enable = true;
  programs.zsh.enable = true;
  services.xserver.windowManager.qtile = {
    enable = true;
    extraPackages =
      python3Packages: with python3Packages; [
        qtile-extras
      ];
  };
  services.flatpak.enable = true;
  environment.systemPackages = with pkgs; [
    wget
    gcc
    git
    curl
    pciutils
    lm_sensors
    pyright
    ruff
    nil
    nixfmt-rfc-style
    tree-sitter
  ];
}
