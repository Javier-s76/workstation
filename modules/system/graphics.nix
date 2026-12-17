{ config, pkgs, ... }: {

   services.xserver.enable = false;
    xdg.portal = {
	enable = true;
	extraPortals = [
		pkgs.xdg-desktop-portal-wlr
		pkgs.xdg-desktop-portal-gtk
	];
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
