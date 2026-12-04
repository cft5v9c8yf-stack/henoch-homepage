import SwiftUI

/// Schwarze Form mit abgerundeten unteren Ecken – verschmilzt optisch mit der Notch.
struct NotchShape: Shape {
    var radius: CGFloat
    var animatableData: CGFloat {
        get { radius }
        set { radius = newValue }
    }
    func path(in rect: CGRect) -> Path {
        var p = Path()
        p.move(to: CGPoint(x: rect.minX, y: rect.minY))
        p.addLine(to: CGPoint(x: rect.maxX, y: rect.minY))
        p.addLine(to: CGPoint(x: rect.maxX, y: rect.maxY - radius))
        p.addQuadCurve(to: CGPoint(x: rect.maxX - radius, y: rect.maxY),
                       control: CGPoint(x: rect.maxX, y: rect.maxY))
        p.addLine(to: CGPoint(x: rect.minX + radius, y: rect.maxY))
        p.addQuadCurve(to: CGPoint(x: rect.minX, y: rect.maxY - radius),
                       control: CGPoint(x: rect.minX, y: rect.maxY))
        p.closeSubpath()
        return p
    }
}

struct IslandView: View {
    @ObservedObject var model: IslandModel
    let openSize: CGSize

    var body: some View {
        let w = model.expanded ? openSize.width : model.notchSize.width
        let h = model.expanded ? openSize.height : model.notchSize.height

        ZStack(alignment: .top) {
            NotchShape(radius: model.expanded ? 26 : 10)
                .fill(Color.black)
                .frame(width: w, height: h)

            if model.expanded {
                content
                    .frame(width: w, height: h)
                    .transition(.opacity.combined(with: .scale(scale: 0.9, anchor: .top)))
            }
        }
        .frame(width: openSize.width, height: openSize.height, alignment: .top)
        .animation(.spring(response: 0.38, dampingFraction: 0.78), value: model.expanded)
    }

    private var content: some View {
        HStack(alignment: .top, spacing: 16) {
            ClockCard()
                .frame(width: 130)
            NoteCard(text: $model.note)
            TimerCard(end: $model.timerEnd)
                .frame(width: 120)
        }
        .padding(.top, model.notchSize.height + 6)
        .padding(.horizontal, 24)
        .padding(.bottom, 18)
    }
}

// MARK: - Karten

struct ClockCard: View {
    var body: some View {
        TimelineView(.periodic(from: .now, by: 1)) { ctx in
            VStack(alignment: .leading, spacing: 4) {
                Text(ctx.date, format: .dateTime.hour().minute())
                    .font(.system(size: 34, weight: .semibold, design: .rounded))
                Text(ctx.date, format: .dateTime.weekday(.wide).day().month(.abbreviated))
                    .font(.system(size: 12))
                    .foregroundStyle(.white.opacity(0.6))
                Spacer(minLength: 0)
            }
            .foregroundStyle(.white)
            .frame(maxWidth: .infinity, alignment: .leading)
        }
    }
}

struct NoteCard: View {
    @Binding var text: String
    var body: some View {
        VStack(alignment: .leading, spacing: 6) {
            Label("Schnellnotiz", systemImage: "note.text")
                .font(.system(size: 11, weight: .medium))
                .foregroundStyle(.yellow)
            TextEditor(text: $text)
                .font(.system(size: 13))
                .scrollContentBackground(.hidden)
                .padding(6)
                .background(Color.white.opacity(0.08), in: RoundedRectangle(cornerRadius: 10))
                .foregroundStyle(.white)
        }
    }
}

struct TimerCard: View {
    @Binding var end: Date?

    var body: some View {
        VStack(alignment: .leading, spacing: 6) {
            Label("Timer", systemImage: "timer")
                .font(.system(size: 11, weight: .medium))
                .foregroundStyle(.orange)
            if let end {
                TimelineView(.periodic(from: .now, by: 1)) { ctx in
                    let left = max(0, Int(end.timeIntervalSince(ctx.date)))
                    Text(String(format: "%02d:%02d", left / 60, left % 60))
                        .font(.system(size: 28, weight: .semibold, design: .rounded).monospacedDigit())
                        .foregroundStyle(left == 0 ? .green : .white)
                }
                Button("Stopp") { self.end = nil }
                    .buttonStyle(.plain)
                    .font(.system(size: 12))
                    .foregroundStyle(.white.opacity(0.6))
            } else {
                ForEach([5, 10, 25], id: \.self) { m in
                    Button("\(m) Min") { end = Date().addingTimeInterval(Double(m) * 60) }
                        .buttonStyle(.plain)
                        .font(.system(size: 12, weight: .medium))
                        .foregroundStyle(.white)
                        .padding(.vertical, 4)
                        .frame(maxWidth: .infinity)
                        .background(Color.white.opacity(0.12), in: Capsule())
                }
            }
            Spacer(minLength: 0)
        }
    }
}
