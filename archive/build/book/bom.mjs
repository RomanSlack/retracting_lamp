import {Workbook,SpreadsheetFile,FileBlob} from '@oai/artifact-tool';
import fs from 'node:fs/promises';
import assert from 'node:assert/strict';
const path='outputs/ori-f-80';
await fs.mkdir(path,{recursive:true});
const read=async file=>{
 const w=await Workbook.fromCSV(await fs.readFile('cad/'+file,'utf8'),{sheetName:'Source'});
 return w.worksheets.getItemAt(0).getUsedRange().values.slice(1);
};
const rows=await read('BOM.csv');
const force=await read('bench-record.csv');
const book=Workbook.create();
const links=[];
function setup(name,title,widths,n){
 const sh=book.worksheets.add(name);
 const end=String.fromCharCode(64+widths.length);
 const all=sh.getRange('A1:'+end+n);
 sh.showGridLines=false;
 all.format.font={name:'Helvetica Neue',size:10,color:'#233B50'};
 all.format.verticalAlignment='center';
 widths.forEach((w,i)=>{sh.getCell(0,i).format.columnWidth=w});
 sh.getRange('B2').values=[[title]];
 sh.getRange('B2').format.font={name:'Helvetica Neue',size:14,bold:true,color:'#233B50'};
 sh.getRange('B2:'+end+'2').format.borders={bottom:{style:'thin',color:'#336B87'}};
 sh.getRange('B2').format.rowHeight=24;
 sh.getRange('B3').values=[[name]];
 sh.getRange('B3').format.font.italic=true;
 return sh;
}
function header(sh,where,names){
 const a=sh.getRange(where);
 a.values=[names];
 a.format.fill='#F2F2F2';
 a.format.font.bold=true;
 a.format.horizontalAlignment='center';
 a.format.rowHeight=14;
}
function edit(r){
 r.format.fill='#FFF1C5';
 r.format.font.color='#1249AB';
 r.format.horizontalAlignment='right';
}
const route=i=>{
 if([1,2,7,9,10].includes(i))return 'Pivot sample';
 if(i===20)return 'Tray';
 if([21,56,57,58,60,68,69].includes(i))return 'Woodshop';
 if([43,44,45,46,48,51,55,64,70].includes(i))return 'Fit sample';
 if(i>=52 && i<=54 || i>=62 && i<=67)return 'Electrical';
 if([16,18,22,23,25,29,32,47,50,59,61].includes(i))return 'Hardware';
 if(i>69)return 'Workshop';
 return 'Machining';
};
const urls={
 56:['Cherry stock','https://www.woodworkerssource.com/shop/product/che124.html'],
 20:['Tray blank','https://www.oshcut.com/materialdetails/steel-a1008-cr'],
 1:['PCBWay','https://www.pcbway.com/helpcenter/quality_control_for_cnc_machining/Why_do_tighter_tolerances_need_to_be_specified_within_a_2D_drawing_.html'],
 5:['JLCCNC','https://jlccnc.com/help/article/cnc-machining-design-guideline']
};
const last=8+rows.length;
const bom=setup('BOM','Ori 360   /   Parts and quotes for one lamp',[2.83203125,7,28,17,8,8,9,13,15,58,25,3,17],last);
const cell=a=>bom.getRange(a);
cell('B5').values=[['Quoted subtotal (USD)']];
cell('D5').formulas=[['=IF(COUNT(H9:H'+last+')=0,"Pending",SUM(I9:I'+last+'))']];
cell('D5').setNumberFormat('"$"#,##0.00');
cell('H5').values=[['Prices missing']];
cell('I5').formulas=[['=COUNTBLANK(H9:H'+last+')']];
cell('J5').values=[['Prices exclude tax and shipping. Use zero for parts on hand.']];
cell('B5:M5').format.rowHeight=18;
cell('B5:I5').format.font.bold=true;
cell('D5').format.horizontalAlignment='right';
cell('B6').values=[['Buy quantities include suggested spares. Enter USD per unit or kit. Count accepted sample parts toward the full build.']];
cell('B6').format.font.italic=true;
header(bom,'B8:K8',['ID','Part','Route','Need','Extra','Buy','USD each','Line USD','Specification in mm unless noted','File or reference']);
cell('M8').values=[['Source']];
cell('M8').format.font.bold=true;
cell('B9:K'+last).format.rowHeight=30;
const add={1:2,2:1,7:4,8:1,9:5,10:6,12:2,16:2,18:2,22:2,23:2,25:3,29:2,32:2,47:2,50:1,57:1,59:2,60:2,71:2};
for(const r of rows){
 const [ident,group,count,part,spec,ref]=r;
 const id=Number(ident),row=id+8;
 const external=String(ref||'').startsWith('https');
 const label=external?'See source':(ref||'');
 const item=id>=33&&id<=42?'Sleeve '+id:part;
 cell('B'+row+':F'+row).values=[[id,item,route(id),Number(count),add[id]||0]];
 cell('J'+row+':K'+row).values=[[spec,label]];
 const citation=urls[id]||(external?[({44:'INJORA',45:'Sugatsune',46:'Sugatsune',48:'Omron',51:'Tayire',61:'Henkel',68:'Osmo'})[id]||'Data sheet',ref]:null);
 if(citation){
  cell('M'+row).values=[[citation[0]]];
  cell('M'+row).format.font.underline='single';
  cell('M'+row).format.font.color='#336B87';
  links.push(['M'+row,citation[1]]);
 }
 const h=spec.length>90?45:spec.length>47?30:part.length>21?30:14;
 cell('B'+row+':M'+row).format.rowHeight=h;
 if(id%2===0)cell('B'+row+':K'+row).format.fill='#F2F7F9';
}
for(const col of ['C','J','K'])cell(col+'9:'+col+last).format.wrapText=true;
cell('G9').formulas=[['=E9+F9']];
cell('G9:G'+last).fillDown();
cell('I9').formulas=[['=IF(H9="","",G9*H9)']];
cell('I9:I'+last).fillDown();
cell('E9:I'+last).format.horizontalAlignment='right';
cell('H9:I'+last).setNumberFormat('"$"#,##0.00');
cell('E9:G'+last).setNumberFormat('#,##0');
edit(cell('F9:F'+last));edit(cell('H9:H'+last));
bom.dataValidations.add({range:'F9:F'+last,rule:{type:'whole',operator:'greaterThanOrEqual',formula1:0}});
bom.dataValidations.add({range:'H9:H'+last,rule:{type:'decimal',operator:'greaterThanOrEqual',formula1:0}});
bom.freezePanes.freezeRows(8);
const test=setup('Bench','Hand lift with the spring and damper removed',[2.83203125,15,17,17,15,15,18,19,16,16,28],19);
test.getRange('B5').values=[['Record the peak upward pull for each cap height with the catch disabled. The limit reserves 0.30 N against a spring at 95% of target.']];
test.getRange('B5').format.font.italic=true;
header(test,'B7:K7',['Lift mm','Top height mm','Eye pitch mm','Target N','Low spring N','Pull limit N','Measured N','Skew mm','Margin N','Observation']);
test.getRange('B8:G18').values=force.map(r=>r.slice(0,6).map(Number));
test.getRange('B8:J18').setNumberFormat('0.000');
test.getRange('B8:J18').format.horizontalAlignment='right';
test.getRange('B8:K18').format.rowHeight=14;
test.getRange('J8').formulas=[['=IF(H8="","",G8-H8)']];
test.getRange('J8:J18').fillDown();
edit(test.getRange('H8:I18'));
edit(test.getRange('K8:K18'));test.getRange('K8:K18').format.horizontalAlignment='left';
test.getRange('J8:J18').conditionalFormats.add('cellIs',{operator:'lessThan',formula:0,format:{fill:'#FCE3DE',font:{color:'#95331A',bold:true}}});
book.recalculate();
assert.equal(rows.length,73);
assert.equal(cell('G9').values[0][0],20);
assert.equal(cell('I5').values[0][0],73);
console.log((await book.inspect({kind:'table',range:'BOM!D5:I10',include:'values,formulas',maxChars:700})).ndjson);
console.log((await book.inspect({kind:'match',searchTerm:'#REF!|#VALUE!|#DIV/0!|#NAME\\?|#N/A|#NUM!|#NULL!',options:{useRegex:true,maxResults:5}})).ndjson);
for(const [sheetName,range,file] of [['BOM','A1:M18','parts'],['BOM','A61:M81','lower'],['Bench','A1:K18','bench']]){
 const image=await book.render({sheetName,range,scale:1,format:'png'});
 await fs.writeFile('build/book/'+file+'.png',new Uint8Array(await image.arrayBuffer()));
}
const outfile=path+'/Ori-F-BOM.xlsx';
await (await SpreadsheetFile.exportXlsx(book)).save(outfile);
await fs.writeFile('build/book/links.json',JSON.stringify(links));
const copy=await SpreadsheetFile.importXlsx(await FileBlob.load(outfile));
const c=copy.worksheets.getItem('BOM'), t=copy.worksheets.getItem('Bench');
c.getRange('H9').values=[[1.25]];c.getRange('H81').values=[[0]];t.getRange('H8').values=[[2.6]];
copy.recalculate();
assert.equal(c.getRange('D5').values[0][0],25);
assert.equal(c.getRange('I5').values[0][0],71);
assert.equal(c.getRange('I81').values[0][0],0);
assert.ok(t.getRange('J8').values[0][0]<0);
console.log('Saved-copy price, zero, missing and bench checks passed');
