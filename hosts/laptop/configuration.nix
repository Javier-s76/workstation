{ ... }: {
    imports = [
      ./hardware-configuration.nix
      ./locale.nix
      ./network.nix
      ./users.nix
      ../../modules/core
      ../../modules/system 
    ];
    system.stateVersion = "26.05";
  }
