const vm=require('vm'), assert=require('node:assert/strict'),fs=require('fs');
const src=fs.readFileSync('measurement.js','utf8');
for(const lang of ['tr','en','de']){
for(const [pathname,hash,search,expected] of [['/','','',1],['/index-en.html','#lumi','',1],['/index-de.html','','',1],['/','#invite/alice','',0],['/','','?name=x',0],['/privacy.html','','',0],['/support.html','','',0]]){
let stored=null, hits=0, scripts=[], reload=0;
function element(){return {setAttribute(){},before(){},querySelector:element,querySelectorAll:()=>[yes,no]}}
let yes=element(),no=element();
let ctx={document:{documentElement:{lang},querySelector:element,createElement:element,head:{appendChild:s=>scripts.push(s)}},location:{origin:'https://mitkarte.app',pathname,hash,search,reload:()=>reload++},window:{beTracker:{t(){hits++}}},addEventListener(){},localStorage:{getItem:()=>stored,setItem:(k,v)=>stored=v}};
vm.runInNewContext(src,ctx);
assert.equal(scripts.length,0);no.onclick();assert.equal(scripts.length,0);yes.onclick();yes.onclick();assert.equal(scripts.length,expected);
scripts[0]?.onload();assert.equal(hits,expected);no.onclick();assert.equal(reload,expected);scripts[0]?.onload();assert.equal(hits,expected);
}}
console.log('21 consent cases passed')
