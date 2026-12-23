// Explicit opt-in only. R4 keeps its original entry points until G3 handoff.
import {exactBytes, verifiedJson, parseUtf8, loadSynthetic} from "../js/data-loader.js";
import {validateV2Manifest, validateV2Payload} from "./synthetic-v2.js";

function manifest(bytes) {
  const value=parseUtf8(bytes,"manifest");
  // Flat transport envelope. JSON.parse alone would silently collapse duplicate keys.
  const keys=new Set();
  const source=new TextDecoder("utf-8",{fatal:true}).decode(bytes);
  for(const match of source.matchAll(/"(?:[^"\\]|\\.)*"\s*:/g)){
    const key=JSON.parse(match[0].slice(0,-1));
    if(keys.has(key)) throw Error("manifest 중복 키");
    keys.add(key);
  }
  return value;
}

const byYear=(a,b)=>a.release_year-b.release_year;
export function adaptV2(payload,m,trust) {
  const p=validateV2Payload(payload,m,trust);
  const c=p.charts;
  const rows=c.release_candidates.toSorted(byYear).map(r=>({...r,year:r.release_year}));
  // Preserve provenance and native counts. A v1-only tooltip or price example
  // cannot be populated by manufacturing a weighted count or a zero.
  const charts={
    ...c,
    genre_share_by_year:c.genre_share_by_year.toSorted(byYear).map(r=>({
      ...r,core_genre_base:r.base
    })),
    price_distribution:c.price_distribution.toSorted((a,b)=>a.lower_krw_inclusive-b.lower_krw_inclusive),
    korean_support_by_year:c.korean_support_by_year.toSorted(byYear),
    choice_funnel:c.choice_funnel.toSorted((a,b)=>a.step-b.step)
  };
  return {
    manifest:m,digest:m.chart_data_sha256,rows,
    fixture:{...p,charts},
    synthetic:true,publication_approved:false
  };
}

// trust is supplied by the reviewed handoff, never by URL parameters or the manifest.
// Reuse v1 transport byte, redirect, same-origin, SHA-256 and UTF-8 checks.
// The independent digest binds the exact payload to the BE strict JSON check.
export async function loadSnapshot(version,trust,signal) {
  if(version===1) return loadSynthetic(signal);
  if(version!==2) throw Error("지원하지 않는 schema_version");
  if(!trust || !/^[0-9a-f]{64}$/.test(trust.sha256) || typeof trust.sha256!=="string" ||
     !trust.windows) throw Error("합성 v2 인계 정보 필요");
  const url=new URL("./data/manifest.json",location.href);
  if(!["http://127.0.0.1:8080","http://127.0.0.1:8081"].includes(url.origin) ||
     url.origin!==location.origin || url.username || url.password) throw Error("로컬 합성 프리뷰만 허용");
  const approved=structuredClone(trust);
  const bytes=await exactBytes(url,signal);
  const digest=Array.from(new Uint8Array(await crypto.subtle.digest("SHA-256",bytes)),
    n=>n.toString(16).padStart(2,"0")).join("");
  if(digest!==approved.manifestHash) throw Error("manifest SHA-256 불일치");
  const m=validateV2Manifest(manifest(bytes),approved.sha256);
  const result=await verifiedJson(url,m.chart_data_path,approved.sha256,"chart_data.json",signal);
  signal?.throwIfAborted();
  return adaptV2(result.payload,m,approved);
}
