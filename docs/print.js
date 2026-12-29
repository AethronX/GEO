const fs=require('fs'),{marked}=require('marked'),{chromium}=require('playwright');
const R='/home/user/GEO/exam-prep/',O='/home/user/GEO/print-pdf/';fs.mkdirSync(O,{recursive:true});
const f=n=>fs.readFileSync('node_modules/@fontsource/'+n).toString('base64');
const fonts=[['Tajawal','tajawal/files/tajawal-arabic-400-normal.woff2',400],['Tajawal','tajawal/files/tajawal-arabic-700-normal.woff2',700],['Inter','inter/files/inter-latin-400-normal.woff2',400],['Inter','inter/files/inter-latin-700-normal.woff2',700]]
 .map(([n,p,w])=>`@font-face{font-family:${n};font-weight:${w};src:url(data:font/woff2;base64,${f(p)})}`).join('');
const rs=fs.readdirSync(R+'retrieval-sheets').sort().map(x=>R+'retrieval-sheets/'+x);
const docs=[
 ['01_Master_Study_Guide',[R+'MASTER_STUDY_GUIDE.md']],
 ['02_Retrieval_Sheets',rs],
 ['03_Question_Bank',[R+'question-bank/QUESTIONS.md']],
 ['04_Question_Bank_ANSWERS',[R+'question-bank/ANSWERS.md']],
 ['05_Mock_Exam_01',[R+'mock-exams/MOCK_EXAM_01.md']],
 ['06_Mock_Exam_01_KEY',[R+'mock-exams/MOCK_EXAM_01_KEY.md']],
 ['07_Mock_Exam_02',[R+'mock-exams/MOCK_EXAM_02.md']],
 ['08_Mock_Exam_02_KEY',[R+'mock-exams/MOCK_EXAM_02_KEY.md']],
 ['09_Final_Revision',[R+'FINAL_REVISION.md']],
 ['10_Course_Coverage_Map',[R+'COURSE_COVERAGE_MAP.md']]];
const css=`${fonts}body{font-family:Inter,Tajawal,sans-serif;font-size:12.5px;line-height:1.75;color:#2b2b2b;margin:0}
p,li,td,th,blockquote,h1,h2,h3{unicode-bidi:plaintext;text-align:start}
h1{font-size:24px;text-align:center;margin-bottom:14px;color:#0b5563;border-bottom:3px solid #0b5563;padding-bottom:4px}h2{font-size:17px;color:#0b5563;background:#eaf4f5;border-right:6px solid #0b5563;border-left:6px solid #0b5563;padding:7px 12px;border-radius:4px;margin-top:22px;break-after:avoid}
h3{font-size:15px;color:#0b5563;border-right:4px solid #e08e0b;border-left:4px solid #e08e0b;padding:0 6px}
table{border-collapse:collapse;width:100%;font-size:11.5px;margin:10px 0}tr:nth-child(even) td{background:#f7fafb}td,th{border:1px solid #cfd8dc;padding:5px 7px;vertical-align:top}th{background:#e6f2f4}tr{break-inside:avoid}
blockquote{background:#fff7e6;border:1px solid #e08e0b;border-radius:6px;margin:8px 0;padding:4px 10px}code{background:#eee;padding:0 3px;border-radius:3px;font-size:12px}
li{margin:4px 0}p{margin:7px 0}input[type=checkbox]{transform:scale(1.3);margin:0 6px}.pb{break-before:page}hr{border:0;border-top:1px dashed #999}`;
(async()=>{const b=await chromium.launch(),p=await b.newPage();
for(const[n,fl]of docs){const small=n.includes('Retrieval');const body=fl.map((x,i)=>`<div class="${i?'pb':''}">${marked.parse(fs.readFileSync(x,'utf8')).replace(/<(p|li|ul|ol|td|th|h[1-3]|blockquote)>/g,'<$1 dir="auto">')}</div>`).join('');
 await p.setContent(`<html dir="auto"><meta charset="utf-8"><style>${css}</style><body style="${small?'font-size:11.5px;line-height:1.55':''}">${body}</body></html>`);
 await p.pdf({path:O+n+'.pdf',format:'A4',margin:{top:'16mm',bottom:'16mm',left:'17mm',right:'17mm'},printBackground:true,displayHeaderFooter:true,headerTemplate:'<span></span>',footerTemplate:'<div style="font-size:8px;width:100%;text-align:center;color:#888"><span class="pageNumber"></span>/<span class="totalPages"></span></div>'});}
await b.close();console.log('ok')})();
