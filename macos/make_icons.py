import os, subprocess, tempfile, shutil

swift_code = """
import Cocoa
func drawIcon(isGenerator: Bool, outputPath: String) {
    let size = NSSize(width: 1024, height: 1024)
    let img = NSImage(size: size)
    img.lockFocus()
    let ctx = NSGraphicsContext.current!.cgContext
    let inset: CGFloat = 100
    let rect = NSRect(x: inset, y: inset, width: 1024 - inset*2, height: 1024 - inset*2)
    let path = NSBezierPath(roundedRect: rect, xRadius: 185, yRadius: 185)
    ctx.saveGState()
    ctx.setShadow(offset: CGSize(width: 0, height: -18), blur: 32, color: NSColor.black.withAlphaComponent(0.45).cgColor)
    NSColor(calibratedRed: 0.06, green: 0.09, blue: 0.16, alpha: 1.0).setFill()
    path.fill()
    ctx.restoreGState()
    path.addClip()

    let colors = isGenerator
        ? [NSColor(calibratedRed: 0.05, green: 0.09, blue: 0.18, alpha: 1.0).cgColor,
           NSColor(calibratedRed: 0.09, green: 0.22, blue: 0.38, alpha: 1.0).cgColor]
        : [NSColor(calibratedRed: 0.07, green: 0.10, blue: 0.20, alpha: 1.0).cgColor,
           NSColor(calibratedRed: 0.16, green: 0.12, blue: 0.34, alpha: 1.0).cgColor]
    let grad = CGGradient(colorsSpace: CGColorSpaceCreateDeviceRGB(), colors: colors as CFArray, locations: [0.0, 1.0])!
    ctx.drawLinearGradient(grad, start: CGPoint(x: 512, y: 924), end: CGPoint(x: 512, y: 100), options: [])

    let borderPath = NSBezierPath(roundedRect: rect.insetBy(dx: 6, dy: 6), xRadius: 180, yRadius: 180)
    borderPath.lineWidth = 10
    (isGenerator ? NSColor(calibratedRed: 0.22, green: 0.74, blue: 0.97, alpha: 0.65)
                 : NSColor(calibratedRed: 0.66, green: 0.55, blue: 0.98, alpha: 0.65)).setStroke()
    borderPath.stroke()

    let strokeColor = isGenerator
        ? NSColor(calibratedRed: 0.22, green: 0.82, blue: 0.98, alpha: 1.0)
        : NSColor(calibratedRed: 0.38, green: 0.90, blue: 0.75, alpha: 1.0)
    strokeColor.setStroke()
    let codePath = NSBezierPath()
    codePath.lineWidth = 44
    codePath.lineCapStyle = .round
    codePath.lineJoinStyle = .round
    codePath.move(to: NSPoint(x: 380, y: 630)); codePath.line(to: NSPoint(x: 240, y: 512)); codePath.line(to: NSPoint(x: 380, y: 394))
    codePath.move(to: NSPoint(x: 644, y: 630)); codePath.line(to: NSPoint(x: 784, y: 512)); codePath.line(to: NSPoint(x: 644, y: 394))
    codePath.move(to: NSPoint(x: 555, y: 660)); codePath.line(to: NSPoint(x: 469, y: 364))
    codePath.stroke()

    if isGenerator {
        let badgeRect = NSRect(x: 630, y: 175, width: 215, height: 110)
        let badgePath = NSBezierPath(roundedRect: badgeRect, xRadius: 32, yRadius: 32)
        NSColor(calibratedRed: 0.02, green: 0.52, blue: 0.78, alpha: 1.0).setFill()
        badgePath.fill()
        let attrs: [NSAttributedString.Key: Any] = [.font: NSFont.systemFont(ofSize: 54, weight: .heavy), .foregroundColor: NSColor.white]
        let label = NSAttributedString(string: "APP", attributes: attrs)
        let lSize = label.size()
        label.draw(at: NSPoint(x: badgeRect.midX - lSize.width/2, y: badgeRect.midY - lSize.height/2))
    }
    img.unlockFocus()
    if let tiff = img.tiffRepresentation, let rep = NSBitmapImageRep(data: tiff),
       let png = rep.representation(using: .png, properties: [:]) {
        try? png.write(to: URL(fileURLWithPath: outputPath))
    }
}
drawIcon(isGenerator: true, outputPath: "/tmp/gen_icon.png")
drawIcon(isGenerator: false, outputPath: "/tmp/app_icon.png")
"""

open("/tmp/make_icons.swift", "w").write(swift_code)
subprocess.run(["swift", "/tmp/make_icons.swift"], check=True)

def build_icns(png_path, icns_path):
    iconset = tempfile.mkdtemp(suffix=".iconset")
    for s in [16, 32, 64, 128, 256, 512]:
        subprocess.run(["sips", "-z", str(s), str(s), png_path, "--out", f"{iconset}/icon_{s}x{s}.png"], stdout=subprocess.DEVNULL, check=True)
        subprocess.run(["sips", "-z", str(s*2), str(s*2), png_path, "--out", f"{iconset}/icon_{s}x{s}@2x.png"], stdout=subprocess.DEVNULL, check=True)
    subprocess.run(["iconutil", "-c", "icns", iconset, "-o", icns_path], check=True)
    shutil.rmtree(iconset)

build_icns("/tmp/gen_icon.png", "/tmp/generator.icns")
build_icns("/tmp/app_icon.png", "/tmp/webapp.icns")
os.remove("/tmp/make_icons.swift")
os.remove("/tmp/gen_icon.png")
os.remove("/tmp/app_icon.png")
