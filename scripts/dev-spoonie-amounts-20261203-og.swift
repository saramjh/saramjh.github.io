// First-party source-bound Open Graph previews for the existing Spoonie quantity case.
// Source: the actual unmodified December 3 Spoonie mobile adjustment screenshot.
// This script draws a clipped view of the real UI; it never redraws numeric values.
import AppKit
import Foundation
import CryptoKit

let width = 1200
let height = 630
let root = CommandLine.arguments.count > 1 ? CommandLine.arguments[1] : "."
let source = URL(fileURLWithPath: root).appendingPathComponent("assets/img/dev/spoonie-amounts-20261203/spoonie-scaled-ingredients-ko.png")
let isKorean = CommandLine.arguments.count > 2 && CommandLine.arguments[2] == "ko"
let lang = isKorean ? "ko" : "en"
let output = URL(fileURLWithPath: root).appendingPathComponent("assets/img/dev/spoonie-amounts-20261203/spoonie-readable-quantities-og-\(lang).png")

guard let actualUI = NSImage(contentsOf: source), let sourceBytes = try? Data(contentsOf: source),
      let sourceImage = NSBitmapImageRep(data: sourceBytes),
      sourceImage.pixelsWide == 780, sourceImage.pixelsHigh == 1860,
      let bitmap = NSBitmapImageRep(bitmapDataPlanes:nil,pixelsWide:width,pixelsHigh:height,bitsPerSample:8,samplesPerPixel:4,hasAlpha:true,isPlanar:false,colorSpaceName:.deviceRGB,bytesPerRow:0,bitsPerPixel:0),
      let context = NSGraphicsContext(bitmapImageRep:bitmap) else {fatalError("Verified original UI PNG or bitmap is unavailable")}

// Refuse to render if the actual first-party source UI is replaced or edited.
let actualSha = SHA256.hash(data:sourceBytes).map { String(format:"%02x",$0) }.joined()
guard actualSha == "8ac4a61894aa04df5c0adeb364667fb6eac65f6c2372330189feb2affd63078f" else {
  fatalError("Original shipped Spoonie mobile UI screenshot has changed")
}

func color(_ hex:Int)->NSColor {NSColor(calibratedRed:CGFloat((hex>>16)&255)/255,green:CGFloat((hex>>8)&255)/255,blue:CGFloat(hex&255)/255,alpha:1)}
func frame(_ x:CGFloat,_ top:CGFloat,_ w:CGFloat,_ h:CGFloat)->NSRect {NSRect(x:x,y:CGFloat(height)-top-h,width:w,height:h)}
func fill(_ x:CGFloat,_ top:CGFloat,_ w:CGFloat,_ h:CGFloat,_ shade:NSColor,_ radius:CGFloat=0) {
  shade.setFill();NSBezierPath(roundedRect:frame(x,top,w,h),xRadius:radius,yRadius:radius).fill()
}
func stroke(_ x:CGFloat,_ top:CGFloat,_ w:CGFloat,_ h:CGFloat,_ shade:NSColor,_ radius:CGFloat=0,_ line:CGFloat=1) {
  let shape=NSBezierPath(roundedRect:frame(x,top,w,h),xRadius:radius,yRadius:radius)
  shape.lineWidth=line;shade.setStroke();shape.stroke()
}
func draw(_ s:String,_ x:CGFloat,_ top:CGFloat,_ w:CGFloat,_ h:CGFloat,_ size:CGFloat,_ shade:NSColor,_ weight:NSFont.Weight = .regular) {
  let ps=NSMutableParagraphStyle();ps.lineBreakMode = .byClipping
  let font=NSFont.systemFont(ofSize:size,weight:weight)
  (s as NSString).draw(in:frame(x,top,w,h),withAttributes:[.font:font,.foregroundColor:shade,.paragraphStyle:ps])
}

NSGraphicsContext.saveGraphicsState();NSGraphicsContext.current=context
context.imageInterpolation = .high
let background=color(0xFAF7F3),ink=color(0x382A22),muted=color(0x765F52),accent=color(0xA74425),border=color(0xE1D4C8)
fill(0,0,1200,630,background)
// Product-specific typography, not an invented mock recipe or stock photo.
draw(isKorean ? "SPOONIE  /  제품 개발 기록" : "SPOONIE  /  PRODUCT ENGINEERING",64,68,645,36,19,accent,.semibold)
draw(isKorean ? "레시피 양 조절," : "Readable recipe",64,158,628,86,62,ink,.bold)
draw(isKorean ? "숫자를 읽기 쉽게" : "quantities",64,243,640,86,62,ink,.bold)
draw(isKorean ? "분수 · 근삿값 · 아주 적은 양" : "Fractions · approximations · tiny amounts",66,365,636,48,27,muted,.regular)
fill(64,456,595,1,border)
draw(isKorean ? "실제 재료량 조절 화면" : "ACTUAL KOREAN APP PREVIEW",66,476,620,30,17,muted,.medium)
draw("1g   ·   약 1.9ml   ·   아주 조금",65,516,640,44,25,ink,.semibold)
draw("PR #54–56   ·   DEC 2026",66,582,500,25,16,muted,.medium)
// Deliberate photographic evidence: clipped first-party UI pixels, exact source proportions.
let right=frame(742,32,414,566)
let shadow=NSShadow();shadow.shadowBlurRadius=20;shadow.shadowOffset=NSSize(width:0,height:-6);shadow.shadowColor=NSColor(calibratedWhite:0.25,alpha:0.10)
NSGraphicsContext.saveGraphicsState();shadow.set();fill(742,32,414,566,color(0xFFFFFF),22);NSGraphicsContext.restoreGraphicsState()
NSGraphicsContext.saveGraphicsState()
NSBezierPath(roundedRect:right,xRadius:22,yRadius:22).addClip()
// Use exactly the top 1066 source pixels; no resampled UI values or composite screenshots.
let srcHeight:CGFloat=1066
let sourceRect=NSRect(x:0,y:1860-srcHeight,width:780,height:srcHeight)
actualUI.draw(in:right,from:sourceRect,operation:.copy,fraction:1)
NSGraphicsContext.restoreGraphicsState()
stroke(742,32,414,566,color(0xDED0C3),22,1)
NSGraphicsContext.restoreGraphicsState()

guard let data=bitmap.representation(using:.png,properties:[:]) else {fatalError("PNG encoding failed")}
try data.write(to:output,options:.atomic)
print("OG_\(lang.uppercased())_GENERATED path=\(output.path) pixels=1200x630 bytes=\(data.count) sourceOriginal=\(source.lastPathComponent)")
