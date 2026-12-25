// scene_info DIR [notext] : one JSON line per jpg with people, faces and text boxes (0-1, y from the top). Apple Vision, offline.
import Foundation
import Vision
let a = CommandLine.arguments
guard a.count >= 2 else { print("usage: scene_info DIR [notext]"); exit(1) }
let read = a.count == 2
func box(_ r: CGRect) -> [Double] { [r.minX, 1 - r.maxY, r.width, r.height].map { (Double($0) * 1000).rounded() / 1000 } }
let files = try FileManager.default.contentsOfDirectory(atPath: a[1]).filter { $0.hasSuffix(".jpg") }.sorted()
for f in files {
  autoreleasepool {
    let h = VNImageRequestHandler(url: URL(fileURLWithPath: a[1] + "/" + f))
    let p = VNDetectHumanRectanglesRequest(); p.upperBodyOnly = false
    let c = VNDetectFaceRectanglesRequest(), b = VNDetectHumanBodyPoseRequest(), t = VNRecognizeTextRequest()
    t.recognitionLevel = .accurate
    try? h.perform(read ? [p, c, t] : [p, c, b])
    var text: [[Any]] = []
    for o in t.results ?? [] { if let s = o.topCandidates(1).first, s.confidence > 0.45 { text.append([s.string, box(o.boundingBox)]) } }
    var pose: [String: [Double]] = [:]                      // joints of the clearest body, y from the top
    if let o = (b.results ?? []).max(by: { $0.confidence < $1.confidence }), let j = try? o.recognizedPoints(.all) {
      let want: [(String, VNHumanBodyPoseObservation.JointName)] = [("ls", .leftShoulder), ("rs", .rightShoulder), ("le", .leftElbow), ("re", .rightElbow), ("lw", .leftWrist), ("rw", .rightWrist), ("root", .root), ("neck", .neck)]
      for (n, k) in want { if let q = j[k], q.confidence > 0.25 { pose[n] = [Double(q.location.x), 1 - Double(q.location.y)].map { ($0 * 1000).rounded() / 1000 } } }
    }
    let d: [String: Any] = ["f": f, "people": (p.results ?? []).map { box($0.boundingBox) }, "faces": (c.results ?? []).map { box($0.boundingBox) }, "text": text, "pose": pose]
    if let j = try? JSONSerialization.data(withJSONObject: d), let s = String(data: j, encoding: .utf8) { print(s) }
  }
}
