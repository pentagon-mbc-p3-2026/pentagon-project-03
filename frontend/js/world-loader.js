// Independent FE test fixture; the BE schema-v1 snapshot remains untouched.
import { verifiedJson, exactBytes, parseUtf8 } from "./data-loader.js";
import { validateWorldManifest, validateWorld } from "./world-model.js";
export async function loadWorldFixture(signal) {
  const url = new URL("./data/fe-dev0702/manifest.json",location.href);
  const m=validateWorldManifest(parseUtf8(await exactBytes(url,signal),"FE manifest"));
  const loaded=await verifiedJson(url,m.fixture_path,m.fixture_sha256,"charts.synthetic.json",signal);
  return {manifest:m,digest:loaded.digest,fixture:validateWorld(loaded.payload)};
}
