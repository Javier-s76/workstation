{ config, pkgs, ... }:

{
  environment.systemPackages = with pkgs; [
    ytermusic
    mpv
    yt-dlp
  ];
}
