{ config, ... }: {
  programs.zsh = {
    enable = true;
    enableCompletion = true;
    autosuggestion.enable = true;
    syntaxHighlighting.enable = true;

    history = {
      size = 10000;
      save = 10000;
      share = true;
      ignoreAllDups = true;
      path = "${config.home.homeDirectory}/.zsh_history";
    };

    shellAliases = {
      ls = "eza --icons";
      ll = "eza -l --icons";
      la = "eza -la --icons";
      ff = "fastfetch -c examples/32";
      update = "sudo nixos-rebuild switch --flake .#nixos";
      hms = "home-manager switch";
      clean = "nix-collect-garbage -d";
    };
  };
}
