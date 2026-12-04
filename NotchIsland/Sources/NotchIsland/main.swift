import AppKit
import SwiftUI

// MARK: - Model

final class IslandModel: ObservableObject {
    @Published var expanded = false
    @Published var note: String = UserDefaults.standard.string(forKey: "quickNote") ?? "" {
        didSet { UserDefaults.standard.set(note, forKey: "quickNote") }
    }
    @Published var timerEnd: Date? = nil
    var notchSize = CGSize(width: 200, height: 32)
}

// MARK: - Panel (darf Tastatureingaben annehmen, ohne die App in den Vordergrund zu holen)

final class IslandPanel: NSPanel {
    override var canBecomeKey: Bool { true }
    override var canBecomeMain: Bool { false }
}

// MARK: - App

final class AppDelegate: NSObject, NSApplicationDelegate {
    let model = IslandModel()
    var panel: IslandPanel!
    var statusItem: NSStatusItem!
    let openSize = CGSize(width: 580, height: 190)
    var monitors: [Any] = []

    func applicationDidFinishLaunching(_ notification: Notification) {
        guard let screen = NSScreen.main else { return }

        // Notch-Größe ermitteln (Fallback für Macs ohne Notch)
        if let l = screen.auxiliaryTopLeftArea, let r = screen.auxiliaryTopRightArea {
            model.notchSize = CGSize(width: screen.frame.width - l.width - r.width,
                                     height: screen.safeAreaInsets.top)
        }

        let frame = NSRect(x: screen.frame.midX - openSize.width / 2,
                           y: screen.frame.maxY - openSize.height,
                           width: openSize.width, height: openSize.height)
        panel = IslandPanel(contentRect: frame,
                            styleMask: [.borderless, .nonactivatingPanel],
                            backing: .buffered, defer: false)
        panel.level = .statusBar
        panel.isOpaque = false
        panel.backgroundColor = .clear
        panel.hasShadow = false
        panel.collectionBehavior = [.canJoinAllSpaces, .fullScreenAuxiliary, .stationary]
        panel.ignoresMouseEvents = true
        panel.contentView = NSHostingView(rootView: IslandView(model: model, openSize: openSize))
        panel.orderFrontRegardless()

        // Maus beobachten: über der Notch aufklappen, außerhalb einklappen
        let handler: (NSEvent) -> Void = { [weak self] _ in self?.mouseMoved() }
        if let g = NSEvent.addGlobalMonitorForEvents(matching: .mouseMoved, handler: handler) { monitors.append(g) }
        if let l = NSEvent.addLocalMonitorForEvents(matching: .mouseMoved, handler: { e in handler(e); return e }) { monitors.append(l) }

        // Menüleisten-Symbol zum Beenden
        statusItem = NSStatusBar.system.statusItem(withLength: NSStatusItem.squareLength)
        statusItem.button?.image = NSImage(systemSymbolName: "capsule.fill", accessibilityDescription: "NotchIsland")
        let menu = NSMenu()
        menu.addItem(withTitle: "NotchIsland beenden", action: #selector(NSApplication.terminate(_:)), keyEquivalent: "q")
        statusItem.menu = menu
    }

    func mouseMoved() {
        guard let screen = panel.screen ?? NSScreen.main else { return }
        let p = NSEvent.mouseLocation
        let size = model.expanded ? openSize : CGSize(width: model.notchSize.width + 16, height: model.notchSize.height + 6)
        let rect = NSRect(x: screen.frame.midX - size.width / 2,
                          y: screen.frame.maxY - size.height,
                          width: size.width, height: size.height + 8) // +8: Rand oben mitnehmen
        let inside = rect.contains(p)
        guard inside != model.expanded else { return }
        model.expanded = inside
        panel.ignoresMouseEvents = !inside
        if inside { panel.makeKey() }
    }
}

let app = NSApplication.shared
let delegate = AppDelegate()
app.delegate = delegate
app.setActivationPolicy(.accessory)
app.run()
