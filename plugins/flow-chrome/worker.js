importScripts("projects.js");

function normalize(value) {
  return value.toLowerCase().normalize("NFKD").replace(/\p{M}/gu, "")
    .replace(/[^a-z0-9]+/g, " ").trim();
}

function identify(item) {
  if (item.incognito || item.byExtensionId || !/\.mp4$/i.test(item.filename)) return;
  let ref;
  try { ref = new URL(item.referrer); } catch { return; }
  if (ref.origin !== "https://flow.google.com") return;
  const id = ref.pathname.match(/^\/project\/([^/]+)/)?.[1];
  const stem = item.filename.split(/[\\/]/).pop().slice(0, -4);
  const words = " " + normalize(stem) + " ";
  const byName = projects.filter(p => p.aliases.some(alias => {
    const key = normalize(alias);
    return key.length >= 5 && words.includes(" " + key + " ");
  }));
  const matches = id ? projects.filter(p => p.ids.includes(id)) : byName;
  if (matches.length !== 1 || byName.some(p => p !== matches[0])) return;
  return {filename: matches[0].name + "_Flow_" + item.id + ".mp4", conflictAction: "uniquify"};
}

chrome.downloads.onDeterminingFilename.addListener((item, suggest) => {
  const result = identify(item);
  if (result) suggest(result);
  else suggest();
});
