# Uplink design

The artwork behind [Uplink](https://github.com/UplinkMessenger/Uplink), and the scripts that turn it into the icons, stickers, effects, sounds and shop cosmetics the app carries. It is apart from the app so that a checkout of the app holds only what the app needs.

## Set up

```sh
git clone --recurse-submodules https://github.com/UplinkMessenger/design.git
```

`uplink/` is the app, pinned at one commit. The scripts read from it and write their results into it. To write into a checkout you already have, name it:

```sh
UPLINK=~/code/Uplink python3 generators/app_icon.py
```

Crystal Valley's pages and the motion lab also show pictures from the [website](https://github.com/UplinkMessenger/website), a repository of its own. `make -C uplink website` puts a copy where they look for it.

Then commit the changed assets there. Run every command from this folder. Each script says at its top what it needs, usually Python with Pillow and NumPy, FFmpeg or libwebp.

## What is here

| Folder | What it holds |
| --- | --- |
| [art](art/) | The source pictures: the app's icon, the loading logo's film, the effect and sticker sheets, and Crystal Valley's drawings |
| [generators](generators/) | Scripts that make the app's assets |
| [cosmetics](cosmetics/) | Scripts that draw the shop's nameplates, frames and name tags, and pages to compare them on |
| [motion-lab](motion-lab/) | A page for trying the app's animations in a browser |
| [figma](figma/) | Copies every screen the app's tests draw into a Figma file |

## Generators

| Script | Makes, in Uplink |
| --- | --- |
| [app_icon.py](generators/app_icon.py) | The icon of every platform, from `art/app-icon.png` |
| [loading_logo.sh](generators/loading_logo.sh) | The logo that turns while the app loads |
| [effect_sprites.py](generators/effect_sprites.py), [effect_anims.py](generators/effect_anims.py) | The characters and props of the message effects |
| [sticker_packs.py](generators/sticker_packs.py) | The sticker packs Love, Party, Sweet and Mischief |
| [cosmetic_art.sh](generators/cosmetic_art.sh) | A shop cosmetic from an animation |
| [soundboard_sounds.py](generators/soundboard_sounds.py) | The Soundboard's own sounds |
| [ui_sounds.py](generators/ui_sounds.py), [render_ui_sounds.py](generators/render_ui_sounds.py) | Interface sounds to choose from, outside the app |
| [map-overview.py](generators/map-overview.py) | The small world map that works offline |

## Cosmetics

The pictures of the nameplates and frames are the app's own drawing, so a Flutter test in the app's checkout makes them:

```sh
cd uplink
make bootstrap
flutter test ../cosmetics/nameplates/render_test.dart
```

They land in `uplink/build/nameplates`. Copy that folder's `site/index.html` beside them to compare them. `avatar_frames`, `profile_frames` and `orbit_set` work the same way. [name_tags/generate.py](cosmetics/name_tags/generate.py) writes the name tags' emblems as Dart, and [crystal_valley](cosmetics/crystal_valley/) animates [Crystal Valley](art/cosmetics/crystal-valley/).

## What stayed in Uplink

- `tool/icons`: the scripts that turn icon packs into Dart, because they rewrite the app's code.
- `tool/design-studio` and `test/studio`: the app's real widgets with sample people. The app's own tests and the website use them too.
- `tool/motion` and `test/motion`: films of the app's animations, which break when the app's code changes and so belong beside it.

[MIT](LICENSE). Crystal Valley's font has [its own license](art/cosmetics/crystal-valley/OFL.txt).
