const list = document.querySelector("main");
if (!projects.length) list.textContent = "Sin proyectos registrados";
for (const p of projects) {
  const row = document.createElement("div");
  row.textContent = p.name.replaceAll("_", " ");
  const detail = document.createElement("span");
  detail.textContent = p.ids.length ? "Por enlace de Flow o nombre del MP4" : "Por nombre del MP4";
  row.append(detail);
  list.append(row);
}
