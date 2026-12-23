const HASH = /^[0-9a-f]{64}$/;
const DATE = "2026-12-21";
const fail = (message) => { throw new Error(message); };
const obj = (value) => value !== null && typeof value === "object" && !Array.isArray(value);
export function validateManifest(m) {
  if (!obj(m) || m.manifest_version !== 1 || m.schema_version !== 1 ||
      m.data_kind !== "synthetic" || m.scope !== "synthetic_dev" ||
      m.publication_approved !== false || m.analytics_zip_sha256 !== null ||
      m.source_integrated_sha256 !== null || m.generated_on_kst !== DATE) fail("합성 manifest 규격 또는 승인 범위 불일치");
  if (typeof m.chart_data_sha256 !== "string" || !HASH.test(m.chart_data_sha256)) fail("manifest SHA-256 형식 오류");
  if (m.chart_data_path !== m.chart_data_sha256 + "/chart_data.json") fail("manifest 데이터 경로 오류");
  return m;
}
export function validatePayload(p, m) {
  if (!obj(p) || p.schema_version !== 1 || p.project !== "PENTAGON" ||
      p.scope !== "synthetic_dev" || p.generated_on_kst !== m.generated_on_kst ||
      !obj(p.charts) || Object.keys(p.charts).length !== 1) fail("합성 데이터 스키마 오류");
  const rows = p.charts.release_candidates;
  if (!Array.isArray(rows) || rows.length !== 10) fail("출시 후보 행 수 오류");
  const years = new Set();
  for (const row of rows) {
    if (!obj(row) || !Number.isInteger(row.year) || row.year < 2017 || row.year > 2026 ||
        years.has(row.year) || !Number.isSafeInteger(row.candidate_count) || row.candidate_count < 0 ||
        typeof row.partial_year !== "boolean" || row.partial_year !== (row.year === 2026)) fail("연도·후보 수·부분연도 타입 또는 범위 오류");
    years.add(row.year);
  }
  return [...rows].sort((a,b) => a.year-b.year);
}
export function parseUtf8(bytes, label) {
  try { return JSON.parse(new TextDecoder("utf-8", {fatal:true}).decode(bytes)); }
  catch { return fail(label + " UTF-8/JSON 파싱 오류"); }
}
export async function exactBytes(url, signal) {
  const response = await fetch(url, {cache:"no-store", redirect:"error", credentials:"same-origin", signal});
  if (!response.ok) fail("HTTP " + response.status + " · " + url.pathname.split("/").pop());
  if (new URL(response.url).origin !== location.origin) fail("다른 origin 거부");
  return response.arrayBuffer();
}
export async function verifiedJson(manifestUrl,path,hash,filename,signal) {
  const url=new URL(path,manifestUrl), expected=new URL(hash+"/"+filename,manifestUrl);
  if(url.origin!==location.origin||url.href!==expected.href) fail("데이터 경로 이탈");
  const bytes=await exactBytes(url,signal);
  if(!window.isSecureContext||!crypto.subtle) fail("Web Crypto SHA-256 사용 불가");
  const digest=Array.from(new Uint8Array(await crypto.subtle.digest("SHA-256",bytes)),b=>b.toString(16).padStart(2,"0")).join("");
  if(digest!==hash) fail("SHA-256 불일치 · 신규 데이터 차단");
  return {digest,payload:parseUtf8(bytes,filename)};
}
export async function loadSynthetic(signal) {
  const manifestUrl=new URL("./data/manifest.json",location.href);
  const m=validateManifest(parseUtf8(await exactBytes(manifestUrl,signal),"manifest"));
  const result=await verifiedJson(manifestUrl,m.chart_data_path,m.chart_data_sha256,"chart_data.json",signal);
  return {manifest:m,rows:validatePayload(result.payload,m),digest:result.digest};
}
