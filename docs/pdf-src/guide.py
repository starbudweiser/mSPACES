"""mSPACES, document « Guide de l'utilisateur » (FR | EN)."""
from socle_pdf import *

d = Doc("guide", ("Guide de l'utilisateur", "User guide"), "cover-guide.jpg")
d.cover(("Installer mSPACES, placer les séparateurs, choisir leur style et gérer les mises à jour.",
         "Install mSPACES, place separators, pick their style and manage updates."))
d.toc()

d.opener("1", ("Prise en main", "Getting started"),
         ("Installer l'appli et poser le premier séparateur.", "Install the app and place your first separator."),
         "start.jpg", ("Démarrer", "Start"))

d.add(title(("Installation", "Installation"), ("Installer et ouvrir", "Install and open")) +
      steps([("Téléchargez <b>mSPACES.zip</b> sur la page des versions : github.com/starbudweiser/mSPACES/releases/latest.",
              "Download <b>mSPACES.zip</b> from the releases page: github.com/starbudweiser/mSPACES/releases/latest."),
             ("Décompressez l'archive et placez <b>mSPACES.app</b> dans Applications.", "Unzip it and move <b>mSPACES.app</b> to your Applications folder."),
             ("Ouvrez l'appli. Une barre verticale apparaît dans la barre des menus : c'est votre premier séparateur.", "Open the app. A vertical bar appears in the menu bar. That is your first separator."),
             ("Maintenez <kbd>⌘</kbd> et faites-la glisser à l'endroit voulu.", "Hold <kbd>⌘</kbd> and drag it where you want it.")]) +
      note(("Il faut un Mac Apple Silicon avec macOS 13 Ventura ou plus récent. L'appli n'a pas d'icône dans le Dock.",
            "You need an Apple Silicon Mac with macOS 13 Ventura or later. The app has no Dock icon.")) +
      shot("barre", ("Exemple avec trois séparateurs.", "An example with three separators."), width="82mm"),
      ("Démarrer", "Start"))

d.opener("2", ("Les séparateurs", "Separators"),
         ("Ajouter, déplacer, retirer et choisir l'apparence.", "Add, move, remove and choose how they look."),
         "styles.jpg", ("Séparateurs", "Separators"), right=True)

d.add(title(("Menu", "Menu"), ("Le menu d'un séparateur", "A separator's menu")) +
      shot_side("menu",
        "<p>Un clic sur un séparateur ouvre son menu.</p><p><b>Nouveau</b> ajoute un séparateur de style barre.</p><p><b>Supprimer</b> retire celui sur lequel vous avez cliqué. S'il n'en reste qu'un, la commande ne fait rien.</p><p>Sous <b>Séparateur</b>, la coche indique le style actuel.</p><p>La ligne grisée rappelle le geste pour déplacer.</p>",
        "<p>Click a separator to open its menu.</p><p><b>New</b> adds a separator in the bar style.</p><p><b>Remove</b> deletes the one you clicked. If only one is left, the command does nothing.</p><p>Under <b>Separator</b>, the check mark shows the current style.</p><p>The greyed line is a reminder of how to move it.</p>", width="50mm"),
      ("Séparateurs", "Separators"))

d.add(title(("Styles", "Styles"), ("Six apparences", "Six looks")) +
      shot("styles", ("De gauche à droite : tiret long, tiret, barre et point. L'espace et la tabulation restent invisibles.",
                      "Left to right: long dash, dash, bar and dot. The space and tab styles are invisible."), width="70mm") +
      table((["Style", "Dans le menu", "Largeur"], ["Style", "In the menu", "Width"]),
            [(["Espace", "espace", "10 points"], ["Space", "space", "10 points"]),
             (["Tabulation", "tabulation", "34 points"], ["Tab", "tab", "34 points"]),
             (["Point", ".", "10 points"], ["Dot", ".", "10 points"]),
             (["Barre", "|", "10 points"], ["Bar", "|", "10 points"]),
             (["Tiret", "–", "14 points"], ["Dash", "–", "14 points"]),
             (["Tiret long", "—", "20 points"], ["Long dash", "—", "20 points"])]) +
      note(("Pour cliquer sur un espace ou une tabulation, visez le vide qu'ils laissent entre deux icônes.",
            "To click a space or a tab, aim at the gap it leaves between two icons.")),
      ("Séparateurs", "Separators"))

d.opener("3", ("Réglages et mises à jour", "Settings and updates"),
         ("Le reste du menu : ouverture de session, mises à jour, À propos, quitter.", "The rest of the menu: login, updates, About and quit."),
         "settings.jpg", ("Réglages", "Settings"))

d.add(title(("Réglages", "Settings"), ("Au quotidien", "Day to day")) +
      table((["Commande", "Effet"], ["Command", "What it does"]),
            [(["Lancer à l'ouverture de session", "ouvre mSPACES quand vous ouvrez votre session"], ["Launch at Login", "opens mSPACES when you log in"]),
             (["Installer automatiquement les mises à jour", "activé au départ"], ["Install Updates Automatically", "on by default"]),
             (["Rechercher une mise à jour…", "cherche tout de suite une nouvelle version"], ["Check for Updates…", "looks for a new version right away"]),
             (["À propos de mSPACES", "version, aide courte et lien de soutien"], ["About mSPACES", "version, short help and support link"]),
             (["Quitter mSPACES", "les séparateurs disparaissent jusqu'à la prochaine ouverture"], ["Quit mSPACES", "separators disappear until you open the app again"])]) +
      h3(("Mises à jour", "Updates")) +
      bullets([("L'appli interroge GitHub environ une fois par jour.", "The app checks GitHub about once a day."),
               ("Avec l'installation automatique, elle télécharge la nouvelle version, vérifie sa signature, se remplace et redémarre.", "With automatic installation on, it downloads the new version, checks its signature, replaces itself and restarts."),
               ("Si vous décochez l'option, elle vous demande avant d'installer.", "If you turn the option off, it asks before installing.")]),
      ("Réglages", "Settings"))

d.add(title(("À propos", "About"), ("La fenêtre « À propos »", "The About window")) +
      shot("apropos", ("La version installée, un rappel des gestes et le lien de soutien.", "The installed version, a short reminder and the support link."), width="60mm"),
      ("Réglages", "Settings"))

d.chapter("4", ("Dépannage et licence", "Troubleshooting and license"))
d.add(title(("Dépannage", "Troubleshooting"), ("En cas de souci", "If something is off")) +
      table((["Situation", "Que faire"], ["Situation", "What to do"]),
            [(["Un séparateur n'est pas au bon endroit", "maintenez <kbd>⌘</kbd> et faites-le glisser"], ["A separator is in the wrong place", "hold <kbd>⌘</kbd> and drag it"]),
             (["Je ne vois plus mes séparateurs", "rouvrez mSPACES ; sur une barre pleine, quittez des applis pour libérer de la place"], ["My separators are gone", "open mSPACES again; on a full menu bar, quit some apps to free up room"]),
             (["« Mise à jour impossible. »", "vérifiez la connexion, ou téléchargez la version à la main sur GitHub"], ["“Update failed.”", "check your connection, or download the release by hand from GitHub"]),
             (["Désinstaller", "décochez « Lancer à l'ouverture de session », quittez l'appli, puis mettez-la à la corbeille"], ["Uninstall", "turn off “Launch at Login”, quit the app, then move it to the Trash"])]) +
      identity("mSPACES, licence MIT, en l'état et sans garantie. Questions et bugs : les Issues du dépôt GitHub.",
               "mSPACES, MIT license, as is and without warranty. Questions and bugs: the Issues page of the GitHub repository."),
      ("Dépannage", "Troubleshooting"))
