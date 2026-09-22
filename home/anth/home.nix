{ ... }: {
    imports = [
      ../programs
    ];
    home.username = "anth";
    home.homeDirectory = "/home/anth";

    home.stateVersion = "26.05";
    programs.home-manager.enable = true;
  }
