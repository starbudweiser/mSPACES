# mSPACES: user guide

Version 1.0.4 · Apple Silicon Mac, macOS 13 Ventura or later · DESKTOP MAC TOOLKIT

mSPACES adds separators to the menu bar so you can sort icons into groups.

![Menu bar icons split into groups](img/barre-en.png)

## Install

1. Download `mSPACES.zip` from the [releases page](https://github.com/starbudweiser/mSPACES/releases/latest).
2. Unzip it and move `mSPACES.app` to your Applications folder.
3. Open the app. A vertical bar appears in the menu bar. That is your first separator. The app has no Dock icon.

## Place separators

Hold Command (⌘) and drag a separator where you want it. You can arrange other apps' icons the same way. macOS remembers where each separator sits.

## The separator menu

Click a separator to open its menu.

![A separator's menu](img/menu-en.png)

| Command | What it does |
| --- | --- |
| New | adds a separator in the bar style |
| Remove | deletes the separator you clicked; does nothing if only one is left |
| Separator | picks the style of this separator |
| Launch at Login | opens mSPACES when you log in |
| Install Updates Automatically | on by default |
| Check for Updates… | looks for a new version right away |
| About mSPACES | version, short help, support link |
| Quit mSPACES | removes the separators until you open the app again |

## Styles

| In the menu | Style | Width |
| --- | --- | --- |
| space | blank | 10 points |
| tab | wide blank | 34 points |
| . | dot | 10 points |
| \| | bar | 10 points |
| – | dash | 14 points |
| — | long dash | 20 points |

![The visible styles in the menu bar: long dash, dash, bar, dot](img/styles-en.png)

To click a space or a tab, aim at the gap it leaves between two icons.

## Updates

The app checks GitHub about once a day. With automatic installation on, it downloads the new version, checks its signature, replaces itself and restarts. If you turn the option off, it asks before installing. It uses the network for nothing else.

## Languages

French, English, Spanish and Italian, based on your Mac's preferred languages. English otherwise.

## Troubleshooting

- Separators are gone: open mSPACES again. On a full menu bar, quit some apps to free up room.
- "Update failed.": check your connection, or download the release by hand.
- Uninstall: turn off "Launch at Login", quit the app, then move it to the Trash.

## License and support

MIT License, as is and without warranty. Questions and bugs: [GitHub Issues](https://github.com/starbudweiser/mSPACES/issues). The app is free. You can support the project on [GitHub Sponsors](https://github.com/sponsors/starbudweiser) if you wish.
