{ pkgs, ... }: {
    imports = [
      ./cursor.nix
      ./eza.nix
      ./firefox.nix
      ./starship.nix
      ./zsh.nix
      ./noctalia.nix
      ./git.nix
    ];

    home.packages = with pkgs; [
      neovim
      ripgrep
      fd
      jq
      kitty
      yazi
      ranger
      onefetch
      btop
      tmux
      fastfetch
    ];
  }
