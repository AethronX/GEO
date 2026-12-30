// usage: node pdf_render.js in.html out.pdf [margin_mm]   (injects Tajawal/Inter at /*FONTS*/)
const fs=require('fs');const {chromium}=require('playwright');const [,,inp,out,mg='13']=process.argv;
const f=n=>fs.readFileSync(__dirname+'/../node_modules/@fontsource/'+n).toString('base64');
const fonts=[['Tajawal','tajawal/files/tajawal-arabic-400-normal.woff2',400],['Tajawal','tajawal/files/tajawal-arabic-700-normal.woff2',700],['Inter','inter/files/inter-latin-400-normal.woff2',400],['Inter','inter/files/inter-latin-700-normal.woff2',700]].map(([n,p,w])=>'@font-face{font-family:'+n+';font-weight:'+w+';src:url(data:font/woff2;base64,'+f(p)+')}').join('');
(async()=>{const b=await chromium.launch();const p=await b.newPage();await p.setContent(fs.readFileSync(inp,'utf8').replace('/*FONTS*/',fonts),{waitUntil:'networkidle'});
await p.pdf({path:out,format:'A4',printBackground:true,margin:{top:mg+'mm',bottom:mg+'mm',left:mg+'mm',right:mg+'mm'}});await b.close()})();
