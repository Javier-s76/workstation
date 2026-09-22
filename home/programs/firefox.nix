{ ... }: {
  programs.firefox = {
    enable = true;
    policies = {
      DisableTelemetry = true;
      DisableFirefoxStudies = true;
      DisablePocket = true;
      DisplayBookmarksToolbar = "always";
      DontCheckDefaultBrowser = true;
      HardwareAcceleration = true;
      SearchBar = "unified";
      ExtensionSettings = {
        "uBlock0@raymondhill.net" = {
          installation_mode = "force_installed";
          install_url = "https://mozilla.org";
        };
      };
      Preferences = {
        "dom.security.https_only_mode" = true;
        "browser.download.panel.shown" = true;
        "identity.fxaccounts.enabled" = false; 
      };
    };
    profiles.anth = {
      isDefault = true;
      search.default = "DuckDuckGo";
      search.force = true;
    };
  };
}

