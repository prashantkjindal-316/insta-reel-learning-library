// Reads on-screen text from video frames with Apple's Vision framework (runs fully on this Mac).
// Build: swiftc -O tools/ocr.swift -o .tmp/bin/ocr    Use: .tmp/bin/ocr frame1.jpg frame2.jpg ...
import AppKit
import Foundation
import Vision

for path in CommandLine.arguments.dropFirst() {
  autoreleasepool {
    guard let image = NSImage(contentsOfFile: path),
      let cg = image.cgImage(forProposedRect: nil, context: nil, hints: nil)
    else { return }
    let request = VNRecognizeTextRequest()
    request.recognitionLevel = .accurate
    request.usesLanguageCorrection = false
    try? VNImageRequestHandler(cgImage: cg, options: [:]).perform([request])
    print("### " + path)
    for result in request.results ?? [] {
      if let top = result.topCandidates(1).first, top.confidence > 0.4 { print(top.string) }
    }
  }
}
