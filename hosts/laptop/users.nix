{ pkgs, ... }: {
    users.defaultUserShell = pkgs.zsh;
    users.users.anth = {
      isNormalUser = true;
      extraGroups = [ "wheel" "video" "audio" "networkmanager" ];
      packages = with pkgs; [ tree ];
    };
  }
