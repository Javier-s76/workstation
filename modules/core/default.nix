{ ... }: {
  imports = [
      ./boot.nix
      ./nix-settings.nix
      ./plymouth.nix
      ./zram.nix
    ];
  }
