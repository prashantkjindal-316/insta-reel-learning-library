// person_mask IN_DIR OUT_DIR : white-on-black person masks for every jpg, using Apple Vision (offline).
import Foundation
import Vision
import CoreImage
let a = CommandLine.arguments
guard a.count == 3 else { print("usage: person_mask IN_DIR OUT_DIR"); exit(1) }
let fm = FileManager.default, ctx = CIContext()
let files = try fm.contentsOfDirectory(atPath: a[1]).filter { $0.hasSuffix(".jpg") }.sorted()
let req = VNGeneratePersonSegmentationRequest()
req.qualityLevel = .accurate
req.outputPixelFormat = kCVPixelFormatType_OneComponent8
let seq = VNSequenceRequestHandler()
for f in files {
  autoreleasepool {
    guard let img = CIImage(contentsOf: URL(fileURLWithPath: a[1] + "/" + f)) else { return }
    try? seq.perform([req], on: img)
    guard let b = req.results?.first?.pixelBuffer else { return }
    let m = CIImage(cvPixelBuffer: b)
    let s = m.transformed(by: CGAffineTransform(scaleX: img.extent.width / m.extent.width, y: img.extent.height / m.extent.height))
    let out = URL(fileURLWithPath: a[2] + "/" + f.replacingOccurrences(of: ".jpg", with: ".png"))
    try? ctx.writePNGRepresentation(of: s, to: out, format: .L8, colorSpace: CGColorSpaceCreateDeviceGray())
  }
}
