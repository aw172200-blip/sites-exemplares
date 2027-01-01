// Uso: node galeria/fotografar.js  -> atualiza capa.jpg (1200x630) e celular.jpg de cada modelo
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
(async()=>{const b=await chromium.launch();const ms=fs.readdirSync(__dirname).filter(d=>fs.existsSync(path.join(__dirname,d,'index.html')));
await Promise.all(ms.map(async m=>{const u='file://'+path.join(__dirname,m,'index.html');
for(const [n,w,h] of [['capa',1200,630],['celular',390,844]]){const p=await b.newPage({viewport:{width:w===1200?1440:w,height:w===1200?756:h}});await p.goto(u);await p.waitForTimeout(3200);await p.screenshot({path:path.join(__dirname,m,n+'.jpg'),type:'jpeg',quality:80});await p.close()}}));
await b.close()})()
