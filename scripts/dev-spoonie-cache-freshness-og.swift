// Source-bound first-party Spoonie architecture illustration, not a function-savings chart.
// Native original source at 2026-12-03 main 296dd4e5a0850cb025e05144efa606322ac2fce8,
// merged PRs #57 (public topic/partner), #58 (auth static shell), #59 (reverted
// longer fallback), #60 (600 s restored, prefetch removed), #61 (invalidation retry).
// No product screenshots, third-party recipe media, simulated metrics, or paid APIs.
import AppKit
import Foundation

let width = 1200, height = 630
let root = CommandLine.arguments.count > 1 ? CommandLine.arguments[1] : "."
let lang = CommandLine.arguments.count > 2 ? CommandLine.arguments[2] : "en"
guard lang == "ko" || lang == "en" else {fatalError("Language must be ko or en")}
let output = URL(fileURLWithPath:root).appendingPathComponent("assets/img/dev/spoonie-cache-freshness-20261203/spoonie-public-cache-freshness-\(lang).png")
let folder = output.deletingLastPathComponent()
try FileManager.default.createDirectory(at:folder,withIntermediateDirectories:true)
guard let rep = NSBitmapImageRep(bitmapDataPlanes:nil,pixelsWide:width,pixelsHigh:height,bitsPerSample:8,samplesPerPixel:4,hasAlpha:true,isPlanar:false,colorSpaceName:.deviceRGB,bytesPerRow:0,bitsPerPixel:0),let graphics=NSGraphicsContext(bitmapImageRep:rep) else {fatalError("Canvas unavailable")}
func rgb(_ h:Int)->NSColor {NSColor(calibratedRed:CGFloat((h>>16)&255)/255,green:CGFloat((h>>8)&255)/255,blue:CGFloat(h&255)/255,alpha:1)}
func box(_ x:CGFloat,_ top:CGFloat,_ w:CGFloat,_ h:CGFloat)->NSRect {NSRect(x:x,y:CGFloat(height)-top-h,width:w,height:h)}
func fill(_ x:CGFloat,_ t:CGFloat,_ w:CGFloat,_ h:CGFloat,_ col:NSColor,_ radius:CGFloat=0){col.setFill();NSBezierPath(roundedRect:box(x,t,w,h),xRadius:radius,yRadius:radius).fill()}
func stroke(_ x:CGFloat,_ t:CGFloat,_ w:CGFloat,_ h:CGFloat,_ col:NSColor,_ radius:CGFloat=0){col.setStroke();let path=NSBezierPath(roundedRect:box(x,t,w,h),xRadius:radius,yRadius:radius);path.lineWidth=1;path.stroke()}
func write(_ s:String,_ x:CGFloat,_ t:CGFloat,_ w:CGFloat,_ h:CGFloat,_ fontSize:CGFloat,_ color:NSColor,_ weight:NSFont.Weight = .regular){
 let p=NSMutableParagraphStyle();p.lineBreakMode = .byClipping
 (s as NSString).draw(in:box(x,t,w,h),withAttributes:[.font:NSFont.systemFont(ofSize:fontSize,weight:weight),.foregroundColor:color,.paragraphStyle:p])
}
func arrow(_ x:CGFloat,_ top:CGFloat){
 let col=rgb(0xA99388);col.setStroke();let path=NSBezierPath();path.lineWidth=2
 let y=CGFloat(height)-top
 path.move(to:NSPoint(x:x,y:y));path.line(to:NSPoint(x:x+27,y:y));path.move(to:NSPoint(x:x+20,y:y+6));path.line(to:NSPoint(x:x+27,y:y));path.line(to:NSPoint(x:x+20,y:y-6));path.stroke()
}
let bg=rgb(0xFCF9F5),ink=rgb(0x382C26),muted=rgb(0x706259),accent=rgb(0xA64B2D),edge=rgb(0xE5D9CE),white=rgb(0xFFFFFF)
let ko=lang=="ko"
NSGraphicsContext.saveGraphicsState();NSGraphicsContext.current=graphics
fill(0,0,CGFloat(width),CGFloat(height),bg)
fill(64,48,5,28,accent,2)
write(ko ? "SPOONIE  /  공개 페이지와 캐시" : "SPOONIE  /  PUBLIC CACHE BOUNDARIES",84,48,1000,34,20,accent,.semibold)
write(ko ? "요청은 줄이고, 변경은 반영한다" : "Reuse public pages. Refresh changed content.",64,112,1090,72,42,ink,.semibold)
write(ko ? "2026년 12월 3일 병합한 변경의 구조  ·  PR #57–61" : "Architecture of the Dec 3, 2026 merged changes  ·  PRs #57–61",65,195,1080,36,19,muted)
fill(64,244,1072,1,edge)
let lines:[(String,String,String,String)] = ko ? [
 ("공개 탐색","토픽 · 파트너 안내","재사용 가능한 공개 HTML","인증 상태를 섞지 않음"),
 ("계정 진입","로그인 · 가입 등 4개 화면","캐시 가능한 공개 껍데기","계정 상태는 브라우저에서"),
 ("작성자 변경","공개 경로 캐시 무효화","일시 장애에는 한 번 재시도","레시피·토픽의 갱신 간격 600초")
] : [
 ("Public browsing","Topics · partner pages","Reusable public HTML","No private session in shared markup"),
 ("Account entry","Login + three related routes","Cacheable public shell","Session state stays in the browser"),
 ("Author changes","Invalidate affected paths","One transient-failure retry","Recipe / topic fallback: 600 seconds")
]
for (idx,line) in lines.enumerated(){
 let t=CGFloat(278+idx*100)
 let (label,route,result,detail)=line
 fill(64,t,217,64,white,12);stroke(64,t,217,64,edge,12)
 write(label,84,t+14,184,32,21,ink,.medium)
 arrow(292,t+32)
 fill(336,t,356,64,white,12);stroke(336,t,356,64,edge,12)
 write(route,354,t+14,322,32,ko ? 17:18,ink,.medium)
 arrow(703,t+32)
 fill(750,t,386,64,rgb(0xF4ECE5),12);stroke(750,t,386,64,edge,12)
 write(result,768,t+10,352,28,ko ? 18:19,accent,.semibold)
 write(detail,768,t+37,352,20,ko ? 14:15,muted)
}
fill(64,581,1072,1,edge)
write(ko ? "설계 설명도 · 실측 함수 호출 절감량은 확인되지 않음" : "Source-based architecture diagram · function-call savings not measured",65,590,1045,28,16,muted)
NSGraphicsContext.restoreGraphicsState()
guard let data=rep.representation(using:.png,properties:[:]) else{fatalError("PNG encoding failed")}
try data.write(to:output,options:.atomic)
print("SOURCE_BOUND_OG_\(lang) path=\(output.path) dimensions=1200x630 bytes=\(data.count)")
