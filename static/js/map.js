function riskColor(level) {
  if (level === "High" || level === "Warning") return "#EF4444";
  if (level === "Medium") return "#F59E0B";
  return "#16A34A";
}

function markerIcon(color) {
  return L.divIcon({
    className: "",
    html: `<div style="width:18px;height:18px;border-radius:999px;background:${color};border:2px solid #fff;box-shadow:0 2px 6px rgba(0,0,0,.25)"></div>`,
    iconSize: [18, 18],
    iconAnchor: [9, 9],
  });
}

function createResqMap(el, options) {
  const map = L.map(el, { zoomControl: true, scrollWheelZoom: true }).setView(options.center, options.zoom || 6.4);
  L.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png", { attribution: "" }).addTo(map);

  const layers = {
    heatmap: L.layerGroup(),
    ngos: L.layerGroup(),
    shelters: L.layerGroup(),
  };

  (options.predictions || []).forEach((item) => {
    const radius = item.risk_level === "High" ? 38000 : item.risk_level === "Medium" ? 28000 : 18000;
    const circle = L.circle([item.latitude, item.longitude], {
      radius,
      color: riskColor(item.risk_level),
      fillColor: riskColor(item.risk_level),
      fillOpacity: 0.3,
      weight: 0,
    });
    circle.on("click", () => {
      if (typeof options.onSelect === "function") options.onSelect(item);
    });
    circle.addTo(layers.heatmap);
  });

  (options.places || []).forEach((place) => {
    const marker = L.marker([place.latitude, place.longitude], {
      icon: markerIcon(place.type === "ngo" ? "#7C3AED" : "#2563EB"),
    }).bindPopup(`<strong>${place.name}</strong><br>${place.type === "ngo" ? "NGO" : "Shelter"} · ${place.state}`);
    marker.addTo(place.type === "ngo" ? layers.ngos : layers.shelters);
  });

  if (options.showHeatmap !== false) layers.heatmap.addTo(map);
  if (options.showNgos !== false) layers.ngos.addTo(map);
  if (options.showShelters) layers.shelters.addTo(map);

  setTimeout(() => map.invalidateSize(), 200);

  if (options.marker) {
    L.marker(options.marker, { icon: markerIcon("#DC2626") }).addTo(map);
  }

  if (typeof options.onClick === "function") {
    map.on("click", (event) => options.onClick(event.latlng.lat, event.latlng.lng));
  }

  return { map, layers };
}

window.createResqMap = createResqMap;
