{ ... }: {
  programs.git = {
    enable = true;
    settings = {
      user = {
        name = "anth";
        email = "javieralbayero72@gmail.com";
      };
      init.defaultBranch = "main";
      push.autoSetupRemote = true;
    };
  };
}
