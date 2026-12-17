{ pkgs, ... }: {
  imports = [
    ./cursor.nix
    ./eza.nix
    ./starship.nix
    ./zsh.nix
    ./git.nix
    ./desktop.nix
  ];

  home.packages = with pkgs; [
    neovim
    ripgrep
    fd
    jq
    swaybg
    foot
    onefetch
    btop
    tmux
    qbittorrent
    brightnessctl
    fuzzel
    fastfetch
  ];
}
