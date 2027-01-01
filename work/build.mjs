import {FileBlob, SpreadsheetFile} from '@oai/artifact-tool';
import fs from 'node:fs/promises';
const dir='../outputs/Group8-01a2b79f';
await fs.mkdir(dir,{recursive:true});
const data=JSON.parse(await fs.readFile('data.json','utf8'));
const wb=await SpreadsheetFile.importXlsx(await FileBlob.load('../tagging_workbook.xlsx'));
console.log((await wb.inspect({kind:'sheet',include:'id,name',maxChars:800})).ndjson);
const lists=wb.worksheets.getItem('Lists').getRange('A2:K26').values;
const guides=[
'Group 8    |    Nepal 3–1 Bangladesh    |    27 September 2022',
'The faculty video starts at match time 04:17. The missing 00:00–04:17 is unobserved and excluded.',
'Provisional slots    M1 04:17–20:00   /   M2 20:00–40:00   /   M3 40:00–60:00   /   M4 60:00–80:00   /   M5 80:00–end.',
'AI-G8 tags mark intervals. Both adjacent members should check each boundary row. Keep one combined copy.',
'TS = elapsed video minutes and seconds. First half 00:00–43:05 (+2), second half 58:57–108:13 (+4), approximately.',
'Clock est. marks the first-half clock freeze or missing second-half clock. The returning clock lags by about 1:45.',
'Check event. flags uncertain inclusion. Blank results are unresolved. Unknown shirts have no assigned names.',
'Positions are match role estimates. Minutes use reported substitutions on a 90-minute basis, with 45 for half-time.',
'TS    https://www.youtube.com/watch?v=y6rqQDua9Oo',
'Faculty video only. AI review sampled each second and checked close calls with extra frames and commentary.',
'Line-ups and minutes    https://www.11v11.com/matches/nepal-v-bangladesh-27-september-2022-376884/',
'Coverage gaps    Cut at 59:19 and frozen feeds around 75:39–76:08 and 79:11–79:23 (video time).',
'Added time    The clock resets after 89:59. Late times are estimates. Check C38 near elapsed 80:00.',
'Totals    59 entries, 21 fouls and 42 throws. Nine throws also count as entries, giving 113 separate plays.',
'Provisional rows    A27, A38, A45, A49, A57 and C35. A4 counts as an entry. Its first touch is unclear.'
];
const read=wb.worksheets.getItem('README');
const add=read.getRange('A18:A'+(17+guides.length));
add.values=guides.map(s=>[s]);
add.format.columnWidth=129;add.format.rowHeight=23;add.format.verticalAlignment='center';add.format.wrapText=true;
add.format.font={name:'Calibri',size:10,color:'#18384C'};
read.getRange('A18').format={fill:'#163953',font:{bold:true,color:'#FFFFFF',size:12}};
read.getRange('A19:A21').format.fill='#FFF2D3';
read.getRange('A26:A31').format.fill='#EDF6F8';
const common={C:2,E:0,F:1,G:3};
for(const [name,key,width,vals] of [
 ['Players','Players',[12,14,29,14,23,35],{A:1,D:7}],
 ['A_BoxEntries','A',[14,17,10,17,16,12,16,20,16,25,18,26,16,22,65],{...common,H:4,M:5,N:6}],
 ['B_Fouls','B',[14,17,10,17,16,20,12,16,24,16,26,22,25,14,65],{...common,L:7,M:8,N:9}],
 ['C_ThrowIns','C',[14,17,10,17,16,12,12,17,25,18,26,15,18,22,65],{...common,L:10,M:0,N:6}]
]){
 const sh=wb.worksheets.getItem(name),p=key=='Players',end=data[key].length+1,last=p?'F':'O',body=sh.getRange('A2:'+last+end);
 const info=sh.getRange('A1:'+last+'1').values[0];
 console.log(name,JSON.stringify(info));
 body.values=data[key];
 body.format.font={name:'Calibri',size:10,color:'#172F42',italic:false,bold:false};
 body.format.verticalAlignment='center';body.format.rowHeight=p?21:60;
 body.format.fill='#FFFFFF';
 for(let i=2;i<=end;i+=2)sh.getRange('A'+i+':'+last+i).format.fill='#F0F6FA';
 width.forEach((w,i)=>{const col=sh.getRangeByIndexes(0,i,end,1);col.format.columnWidth=w;});
 if(!p){
  sh.getRange('D2:D'+end).setNumberFormat('@');
  const notes=sh.getRange('O2:O'+end);
  notes.format.wrapText=true;
  notes.format.font.color='#3F5669';
  notes.conditionalFormats.addCustom('=COUNTIF(O2,"*Check event.*")>0',{fill:'#FFEFCE',font:{color:'#753408'}});
  sh.getRange('E2:E'+end).conditionalFormats.addCustom('=E2="yes"',{fill:'#FFE1A1',font:{bold:true,color:'#73350E'}});
 }
 const tab=sh.tables.add('A1:'+last+end,true,'G8'+key);
 tab.showFilterButton=true;
 const header=sh.getRange('A1:'+last+'1');
 header.format.fill='#173A54';header.format.font={name:'Calibri',size:10,bold:true,color:'#FFFFFF'};header.format.rowHeight=26;
 header.format.verticalAlignment='center';
 sh.freezePanes.freezeRows(1);sh.freezePanes.freezeColumns(p?1:4);
 for(const [letter,i] of Object.entries(vals)){
 const rg=sh.getRange(letter+'2:'+letter+(p?60:300));
 rg.dataValidation.clear();
 rg.dataValidation={rule:{type:'list',values:lists.map(row=>row[i]).filter(x=>x!==null&&x!==undefined&&x!=='').map(String)}};
 }
 sh.printLayout={...sh.printLayout,orientation:'landscape',fitToPage:true,fitToWidth:1,fitToHeight:0};
}
wb.recalculate();
console.log((await wb.inspect({kind:'region',sheetId:'A_BoxEntries',range:'A2:O3',maxChars:700,tableMaxCols:15})).ndjson);
console.log((await wb.inspect({kind:'match',searchTerm:'#REF!|#DIV/0!|#VALUE!|#N/A|#NAME[?]',options:{useRegex:true,maxResults:5},maxChars:300})).ndjson);
await (await SpreadsheetFile.exportXlsx(wb)).save(dir+'/Group8.xlsx');
// Keep the inspection trace with the build logs, outside the submission.
const trace=dir+'/Group8.xlsx.inspect.ndjson';
try {await fs.rename(trace,'Group8.xlsx.inspect.ndjson');}
catch (error) {if(error.code!=='ENOENT') throw error;}
const saved=await SpreadsheetFile.importXlsx(await FileBlob.load(dir+'/Group8.xlsx'));
for(const [sheetName,range] of Object.entries({README:'A18:A32',Players:'A1:F7',A_BoxEntries:'A1:O6',B_Fouls:'A1:O6',C_ThrowIns:'A1:O6'})){
 const prev=await saved.render({sheetName,range,scale:sheetName.startsWith('README')||sheetName=='Players'?0.9:0.65,format:'png'});
 await fs.writeFile(sheetName+'.png',new Uint8Array(await prev.arrayBuffer()));
}
