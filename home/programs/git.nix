{ ... }: {
  programs.git = {
    enable = true;
    userName = "anth"; # Cambia por tu nombre de GitHub si lo prefieres
    userEmail = "javieralbayero72@gmail.com";

    extraConfig = {
      init.defaultBranch = "main";
      push.autoSetupRemote = true;
    };
  };
}

