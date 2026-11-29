import AppKit

/// Ouvre le menu d'un séparateur sous l'icône réellement affichée.
/// Même règle que `socleShow` dans Socle : avec plusieurs écrans, macOS peut afficher l'icône à un endroit et laisser
/// sa fenêtre ailleurs. Au moment d'un clic dans la barre, un curseur hors de la fenêtre connue fait foi.
extension NSStatusItem {
    @MainActor func showMenu(_ menu: NSMenu) {
        guard let button, let window = button.window else { return }
        var icon = window.convertToScreen(button.convert(button.bounds, to: nil))
        let point = NSEvent.mouseLocation
        if let type = NSApp.currentEvent?.type,
           [.leftMouseDown, .leftMouseUp, .rightMouseDown, .rightMouseUp].contains(type),
           let screen = NSScreen.screens.first(where: { NSMouseInRect(point, $0.frame, false) }) {
            let bar = max(screen.frame.maxY - screen.visibleFrame.maxY, NSStatusBar.system.thickness)
            if point.y >= screen.frame.maxY - bar - 1, !icon.insetBy(dx: -4, dy: -4).contains(point) {
                icon = NSRect(x: point.x - icon.width / 2, y: screen.frame.maxY - bar, width: icon.width, height: icon.height)
            }
        }
        var x = icon.minX
        let center = NSPoint(x: icon.midX, y: icon.midY)
        if let frame = (NSScreen.screens.first(where: { NSMouseInRect(center, $0.frame, false) }) ?? window.screen)?.frame {
            x = min(max(x, frame.minX), frame.maxX - menu.size.width - 4)
        }
        button.highlight(true)
        menu.popUp(positioning: nil, at: NSPoint(x: x, y: icon.minY - 4), in: nil)
        button.highlight(false)
    }
}
