"""mSPACES, document « Présentation » (FR | EN)."""
from socle_pdf import *

d = Doc("presentation", ("Présentation", "Overview"), "cover-presentation.jpg")
d.cover(("Des séparateurs pour ranger la barre des menus du Mac par groupes.",
         "Separators that sort your Mac menu bar into groups."))
d.toc()

d.opener("1", ("Pourquoi mSPACES", "Why mSPACES"),
         ("Au fil des installations, les icônes s'alignent les unes contre les autres en haut de l'écran. mSPACES glisse des repères entre elles pour que vous retrouviez la bonne.",
          "Every new app adds an icon to the top of the screen. mSPACES puts markers between them so you can find the one you want."),
         "why.jpg", ("Présentation", "Overview"))

d.add(title(("Présentation", "Overview"), ("Ce que fait mSPACES", "What mSPACES does")) +
      shot("barre", ("Trois barres verticales séparent les icônes en groupes.", "Three vertical bars split the icons into groups."), width="82mm") +
      cards([("Autant de séparateurs qu'il faut", "Cliquez sur un séparateur et choisissez « Nouveau » pour en ajouter un.",
              "As many as you need", "Click a separator and choose “New” to add another one."),
             ("Six styles", "Espace, tabulation, point, barre, tiret ou tiret long, réglables séparément.",
              "Six styles", "Space, tab, dot, bar, dash or long dash, set one by one."),
             ("Placement à la main", "Maintenez Commande et faites glisser. macOS garde la position.",
              "Place them by hand", "Hold Command and drag. macOS remembers the position."),
             ("Sans fenêtre principale", "L'appli n'apparaît pas dans le Dock. Tout passe par le menu des séparateurs.",
              "No main window", "The app stays out of the Dock. Everything happens in the separator menu.")]),
      ("Présentation", "Overview"))

d.opener("2", ("Comment ça marche", "How it works"),
         ("Chaque séparateur est un élément de la barre des menus, avec son propre menu.",
          "Each separator is a menu bar item with its own menu."),
         "start.jpg", ("Fonctionnement", "How it works"), right=True)

d.add(title(("Fonctionnement", "How it works"), ("En quatre gestes", "In four moves")) +
      shot_side("menu",
        "<p><b>1.</b> Ouvrez mSPACES : un premier séparateur apparaît dans la barre.</p><p><b>2.</b> Maintenez Commande et faites-le glisser entre deux groupes.</p><p><b>3.</b> Cliquez dessus et choisissez « Nouveau » pour le suivant.</p><p><b>4.</b> Choisissez son style dans le même menu.</p>",
        "<p><b>1.</b> Open mSPACES: a first separator appears in the menu bar.</p><p><b>2.</b> Hold Command and drag it between two groups.</p><p><b>3.</b> Click it and choose “New” for the next one.</p><p><b>4.</b> Pick its style in the same menu.</p>", width="50mm"),
      ("Fonctionnement", "How it works"))

d.chapter("3", ("En bref", "At a glance"))
d.add(title(("En bref", "At a glance"), ("Fiche technique", "Facts and limits")) +
      table((["Sujet", "Détail"], ["Topic", "Detail"]),
            [(["Version", "1.0.4, licence MIT, gratuite"], ["Version", "1.0.4, MIT license, free"]),
             (["Système", "Mac Apple Silicon, macOS 13 Ventura ou plus récent"], ["System", "Apple Silicon Mac, macOS 13 Ventura or later"]),
             (["Langues", "français, anglais, espagnol, italien"], ["Languages", "French, English, Spanish, Italian"]),
             (["Réseau", "GitHub, pour chercher et télécharger les mises à jour"], ["Network", "GitHub, to check for and download updates"]),
             (["Mises à jour", "signature vérifiée avant le remplacement de l'appli"], ["Updates", "signature checked before the app is replaced"])]) +
      h3(("Ce que mSPACES ne fait pas", "What mSPACES does not do")) +
      bullets([("Il ne masque aucune icône : il ajoute des repères entre elles.", "It hides no icons. It only adds markers between them."),
               ("Il ne déplace pas les icônes des autres applis. Vous les rangez avec Commande et glisser.", "It does not move other apps' icons. You arrange them with Command-drag."),
               ("Chaque séparateur occupe de la place : sur une barre déjà pleine, préférez les styles étroits.", "Each separator takes room. On a crowded menu bar, pick the narrow styles.")]),
      ("En bref", "At a glance"))

d.chapter("4", ("Licence et soutien", "License and support"))
d.add(title(("Licence et soutien", "License and support"), ("Libre et gratuit", "Free and open source")) +
      identity("mSPACES fait partie du DESKTOP MAC TOOLKIT.", "mSPACES is part of the DESKTOP MAC TOOLKIT.") +
      text(["mSPACES est publié sous <b>licence MIT</b>, en l'état et sans garantie. Le code source est sur <b>github.com/starbudweiser/mSPACES</b>."],
           ["mSPACES is released under the <b>MIT license</b>, as is and without warranty. The source code is at <b>github.com/starbudweiser/mSPACES</b>."], tags=True) +
      note(("<b>Soutenir le projet</b> est facultatif et ne débloque rien. Le lien est dans la fenêtre « À propos » : github.com/sponsors/starbudweiser.",
            "<b>Supporting the project</b> is optional and unlocks nothing. The link is in the About window: github.com/sponsors/starbudweiser.")) +
      stats([("6", ("styles de séparateur", "separator styles")), ("4", ("langues", "languages")), ("1.0.4", ("version décrite ici", "version described here"))]),
      ("Licence", "License"))
