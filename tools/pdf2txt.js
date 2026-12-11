// macOS-only PDF text extraction with PDFKit.  osascript -l JavaScript tools/pdf2txt.js in.pdf out.txt
ObjC.import('Quartz');
function run(argv) {
  const doc = $.PDFDocument.alloc.initWithURL($.NSURL.fileURLWithPath(argv[0]));
  if (doc.isNil()) return 'unreadable';
  const pages = [];
  for (let i = 0; i < doc.pageCount; i++) {
    const s = doc.pageAtIndex(i).string;
    pages.push('--- page ' + (i + 1) + ' ---\n' + (s.isNil() ? '' : s.js));
  }
  const text = pages.join('\n');
  $(text).writeToFileAtomicallyEncodingError(argv[1], true, $.NSUTF8StringEncoding, null);
  return doc.pageCount + ' pages, ' + text.length + ' chars';
}
