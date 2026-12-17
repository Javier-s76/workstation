{ config, ... }:

{
  xdg.configFile = {
    "qtile/config.py".source =
      config.lib.file.mkOutOfStoreSymlink "${config.home.homeDirectory}/workstation/home/config/qtile/config.py";
    "foot/foot.ini".source =
      config.lib.file.mkOutOfStoreSymlink "${config.home.homeDirectory}/workstation/home/config/foot/foot.ini";
    "fuzzel/fuzzel.ini".source =
      config.lib.file.mkOutOfStoreSymlink "${config.home.homeDirectory}/workstation/home/config/fuzzel/fuzzel.ini";
  };
}
