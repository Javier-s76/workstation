{ ... }: {
  programs.git = {
    enable = true;
    settings = {
      user = {
        name = "anth";
        email = "javieralbayero72@gmail.com";
      };
      extraConfig = {
        init.defaultBranch = "main";
        push.autoSetupRemote = true;
        credential.helper = "store";
      };
    };
  };
}
