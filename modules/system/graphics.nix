{ config, pkgs, ... }: {

  services.xserver.enable = false;
  xdg.portal = {
    enable = true;
    extraPortals = [
      pkgs.xdg-desktop-portal-wlr
      pkgs.xdg-desktop-portal-gtk
    ];
    config = {
      commo = {
        default = [ "gtk" ];

        "org.freedesktop.impl.portal.Screencast" = [ "wlr" ];

        "org.freedesktop.impl.portal.Screenshot" = [ "wlr" ];
      };
    };
  };

  hardware.graphics = {
    enable = true;
    enable32Bit = true;
    extraPackages = with pkgs; [
      intel-media-driver
      vulkan-validation-layers
    ];
  };
}
