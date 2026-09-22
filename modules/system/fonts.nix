{ pkgs, ... }: {
    fonts.packages = with pkgs; [
      nerd-fonts.go-mono
      nerd-fonts.fira-code
    ];
  }
