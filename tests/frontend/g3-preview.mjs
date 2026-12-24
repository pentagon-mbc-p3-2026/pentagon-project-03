import fs from "node:fs";
import path from "node:path";
import assert from "node:assert/strict";
import {createHash} from "node:crypto";
import {loadHandoff} from "../../frontend/compat/handoff.js";
import {combination} from "../../frontend/js/world-model.js";
const root=path.resolve("../reference_packages/validation/DEV07_08_20261221");
const run=path.resolve(process.argv[2]);
assert.equal(path.dirname(run),path.join(root,"fe-preview"));
const id="DEV08_04_R1_20261221_64ebb290";
const dir=path.join(run,"site","g3");
const hash="8141ee5d10bc0f70d3dabe9a33bd3fa8e30e65b0eb77bb1d2da6ab695bc6fadf";
const handoff=fs.readFileSync(path.join(root,"be-evidence",id,"FE_HANDOFF.md"),"utf8");
const digests={};
for(const [file,expected] of [["manifest.json","9afdb5b15a60876f684f51c9f26885db175bf68eca974bc936b1855d4c315f78"],[hash+"/chart_data.json",hash]]){
 const from=path.join(root,"be-output",id,"data",file), to=path.join(dir,"data",file);
 assert.ok(handoff.includes(expected));
 const digest=f=>createHash("sha256").update(fs.readFileSync(f)).digest("hex");
 assert.equal(digest(from),expected);
 fs.mkdirSync(path.dirname(to),{recursive:true});
 if(!fs.existsSync(to))fs.copyFileSync(from,to,fs.constants.COPYFILE_EXCL);
 assert.equal(digest(to),expected);
 digests[file]=expected;
}
for(const folder of ["assets","styles","js","compat"])fs.cpSync("frontend/"+folder,dir+"/"+folder,{recursive:true});
const html=fs.readFileSync("frontend/index.html","utf8")
 .replace('<html lang="ko">','<html lang="ko" data-snapshot="synthetic-v2">')
 .replace('SYNTHETIC DATA','SYNTHETIC V2')
 .replace('C01은 합성 출시 후보 스냅샷, C02–C08은 별도의 프런트엔드 합성 자료입니다.','C01–C08은 동일한 합성 v2 스냅샷을 사용합니다. 출시 집계는 2026-11-30까지입니다.')
 .replace('합성 출시 후보 자료 /','합성 출시 후보 자료 · 11월 30일까지 /');
assert.ok(html.includes('data-snapshot="synthetic-v2"'));
fs.writeFileSync(dir+"/index.html",html);
globalThis.location=new URL("http://127.0.0.1:8080/g3/");
globalThis.window={isSecureContext:true};
let fault="";
globalThis.fetch=async url=>{
 assert.ok(url.href.startsWith(location.href+"data/"));
 const file=url.href.slice(location.href.length);
 let bytes=fs.readFileSync(path.join(dir,file));
 if(fault==="schema"&&file==="data/manifest.json")bytes=Buffer.from(bytes.toString().replace('"schema_version": 2','"schema_version": 1'));
 if(fault==="chart"&&file.endsWith("chart_data.json"))bytes=Buffer.concat([bytes,Buffer.from(" ")]);
 return {ok:true,url:url.href,arrayBuffer:async()=>Uint8Array.from(bytes).buffer};
};
const {fixture:f,rows}=await loadHandoff();
assert.deepEqual(rows.map(r=>r.candidate_count),Array.from({length:10},(_,i)=>12+3*i));
const counts=Object.values(f.charts).map(a=>a.length);
assert.deepEqual(counts,[10,30,7,3,3,10,6,3,4]);
const choices={};
for(const [key,expected] of Object.entries({"00":[12,0,0],"01":[7,3,2],"10":[6,3,3],"11":[4,4,4]})){
 const r=combination(f,key[0]==="1",key[1]==="1");
 assert.equal(r.sample_count,12);
 choices[key]=[r.selected_count,r.excluded_known_count,r.unknown_count];
 assert.deepEqual(choices[key],expected);
}
for(fault of ["schema","chart"])await assert.rejects(loadHandoff(),/SHA-256/);
const evidence={id,digests,counts,choices,blocked:["manifest schema change","chart extra byte"],transport:"Node file-backed fetch"};
fs.writeFileSync(run+"/evidence/receipt.json",JSON.stringify(evidence,null,2));
console.log(evidence);
fault='';
