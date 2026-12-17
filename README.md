# Retro Orbit for Homarr

A terminal look for [Homarr](https://homarr.dev) dashboards, like btop: square boxes with each widget's name in the
top border, DM Mono text, block meters, and an ASCII planet behind it all. Nine color themes.

![The Earthrise background: an ASCII planet with a ring](themes/homarr-earthrise.jpg)

## Install

1. Pick a theme below and copy its `.css` file.
2. In Homarr, open **Board settings → Custom CSS**, paste it and save.
3. Upload the matching `.jpg` and set it as the board's background image (size: cover, attachment: fixed).

Each board has its own CSS and background, so repeat this for every board. Use Homarr's dark mode.

| Theme | CSS | Background |
|---|---|---|
| Aurora: forest green | [`Retro-Aurora.css`](themes/Retro-Aurora.css) | [`homarr-aurora.jpg`](themes/homarr-aurora.jpg) |
| Earthrise: ocean and land | [`Retro-Earthrise.css`](themes/Retro-Earthrise.css) | [`homarr-earthrise.jpg`](themes/homarr-earthrise.jpg) |
| Eclipse: black and white | [`Retro-Eclipse.css`](themes/Retro-Eclipse.css) | [`homarr-eclipse.jpg`](themes/homarr-eclipse.jpg) |
| Expedition: blue and sunset | [`Retro-Expedition.css`](themes/Retro-Expedition.css) | [`homarr-expedition.jpg`](themes/homarr-expedition.jpg) |
| Nebula: deep purple | [`Retro-Nebula.css`](themes/Retro-Nebula.css) | [`homarr-nebula.jpg`](themes/homarr-nebula.jpg) |
| Orbit: navy and orange | [`Retro-Orbit.css`](themes/Retro-Orbit.css) | [`homarr-orbit.jpg`](themes/homarr-orbit.jpg) |
| Red planet: navy and mars red | [`Retro-Red-Planet.css`](themes/Retro-Red-Planet.css) | [`homarr-red-planet.jpg`](themes/homarr-red-planet.jpg) |
| Solar: golden yellow | [`Retro-Solar.css`](themes/Retro-Solar.css) | [`homarr-solar.jpg`](themes/homarr-solar.jpg) |
| Stardust: bubblegum pink | [`Retro-Stardust.css`](themes/Retro-Stardust.css) | [`homarr-stardust.jpg`](themes/homarr-stardust.jpg) |

Tested on Homarr 2.14.0 with the Earthrise theme in a desktop browser. The fonts load from Google Fonts.

## Change it

Edit `template.css` or a file in `palettes/`, then run `python3 build.py` to rebuild `themes/`.
To name a widget that only says "widget" in its border, add a line like `.clock-wrapper { --ro-name: "clock"; }`.

The colors come from [Retro Orbit](https://github.com/DamienR1/retro-orbit), a desktop theme for Hyprland.
