// Original source-qualified explanatory diagram; no bird art pixels or third-party media.
// Public official KoreAves https://koreaves.com/updates/female-anatomy-and-guide/ (2026-11-29):
// 606 female illustration files refined, 10 previous retained, one shared male/female
// representation (Eurasian Oystercatcher), sum 617 taxon views.
// Methodology: non-generative bounded edge/colour restoration; source/image QA
// does not certify new biological detail or independent scientific accuracy.
import AppKit
import Foundation
let w=1200, h=630, ko=CommandLine.arguments.last=="ko"
let root=CommandLine.arguments[1],lang=ko ? "ko" : "en"
let out=URL(fileURLWithPath:root).appendingPathComponent("assets/img/dev/koreaves-female-anatomy-guide-20261203/koreaves-female-anatomy-guide-\(lang).png")
try FileManager.default.createDirectory(at:out.deletingLastPathComponent(),withIntermediateDirectories:true)
guard let img=NSBitmapImageRep(bitmapDataPlanes:nil,pixelsWide:w,pixelsHigh:h,bitsPerSample:8,samplesPerPixel:4,hasAlpha:true,isPlanar:false,colorSpaceName:.deviceRGB,bytesPerRow:0,bitsPerPixel:0),let ctx=NSGraphicsContext(bitmapImageRep:img) else {fatalError("PNG drawing unavailable")}
func hex(_ v:Int)->NSColor{NSColor(calibratedRed:CGFloat((v>>16)&255)/255,green:CGFloat((v>>8)&255)/255,blue:CGFloat(v&255)/255,alpha:1)}
func rect(_ x:CGFloat,_ top:CGFloat,_ width:CGFloat,_ ht:CGFloat)->NSRect{NSRect(x:x,y:CGFloat(h)-top-ht,width:width,height:ht)}
func drawBox(_ x:CGFloat,_ top:CGFloat,_ width:CGFloat,_ ht:CGFloat,_ color:NSColor,_ corner:CGFloat=0){color.setFill();NSBezierPath(roundedRect:rect(x,top,width,ht),xRadius:corner,yRadius:corner).fill()}
func rule(_ x:CGFloat,_ top:CGFloat,_ width:CGFloat,_ color:NSColor){drawBox(x,top,width,1,color)}
func txt(_ t:String,_ x:CGFloat,_ top:CGFloat,_ width:CGFloat,_ ht:CGFloat,_ size:CGFloat,_ color:NSColor,_ weight:NSFont.Weight = .regular){let p=NSMutableParagraphStyle();p.lineBreakMode = .byTruncatingTail;(t as NSString).draw(in:rect(x,top,width,ht),withAttributes:[.font:NSFont.systemFont(ofSize:size,weight:weight),.foregroundColor:color,.paragraphStyle:p])}
let bg=hex(0xFAFCF9),ink=hex(0x223D35),muted=hex(0x53685F),accent=hex(0x247254),line=hex(0xDCE8E0),panel=hex(0xEFF5F0)
NSGraphicsContext.saveGraphicsState();NSGraphicsContext.current=ctx
drawBox(0,0,1200,630,bg)
drawBox(64,42,5,30,accent,2)
txt(ko ? "KOREAVES / 암컷 해부학 도판 · GUIDE" : "KOREAVES / FEMALE ANATOMY & GUIDE",84,44,1000,34,21,accent,.semibold)
txt(ko ? "617개 도판의 처리 결과를 구분하다" : "617 taxon views. Three documented outcomes.",64,111,1085,74,41,ink,.semibold)
txt(ko ? "2026년 11월 29일 공개 변경 사항 · 기술 검증과 생물학적 검증은 다름" : "November 29, 2026 release · technical QA is not biological validation",64,192,1085,36,18,muted)
rule(64,244,1072,line)
let rows:[(String,String,String)]=ko ? [("606","도판 선명도 개선","국소 경계·색 경계 조정"),("10","기존 암컷 도판 유지","검토·품질 기준 통과 전 보존"),("1","암수 공통 도판","검은머리물떼새")]:[("606","Refined female art","Bounded edge and colour restoration"),("10","Previous female art retained","No forced replacement"),("1","Shared male / female art","Eurasian Oystercatcher")]
for (i,r) in rows.enumerated(){let y=CGFloat(281+i*93);drawBox(64,y,1072,75,panel,12);txt(r.0,86,y+7,120,60,42,accent,.semibold);txt(r.1,244,y+8,365,32,22,ink,.semibold);txt(r.2,623,y+21,479,29,ko ? 18:17,muted)}
rule(64,579,1072,line)
txt(ko ? "출처: KoreAves 공식 업데이트 · 독립적인 생물학적 정확성 인증 수치가 아님" : "Source: KoreAves release note · not a count of scientific accuracy approvals",64,590,1072,27,16,muted)
NSGraphicsContext.restoreGraphicsState()
guard let data=img.representation(using:.png,properties:[:]) else {fatalError("PNG encode failed")}
try data.write(to:out,options:.atomic)
print("ART_\(lang) path=\(out.path) size=\(data.count) dims=1200x630")
