
function riskColor(level) {
  if (level === "High") return "#EF4444";
  if (level === "Medium") return "#F59E0B";
  return "#16A34A";
}

function markerIcon(color) {
  return L.divIcon({
    className: "",
    html: `<div style="
      width:18px;
      height:18px;
      border-radius:999px;
      background:${color};
      border:2px solid #fff;
      box-shadow:0 2px 6px rgba(0,0,0,.25)">
    </div>`,
    iconSize: [18, 18],
    iconAnchor: [9, 9],
  });
}

function createResqMap(el, options) {

  const map = L.map(el, {
    zoomControl: true,
    scrollWheelZoom: true,
  }).setView(options.center, options.zoom || 6.4);

  L.tileLayer(
    "https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png",
    {
      attribution:
        '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors',
    }
  ).addTo(map);

  const layers = {
    heatmap: L.layerGroup(),
    predictions: L.layerGroup(),
    ngos: L.layerGroup(),
    shelters: L.layerGroup(),
  };


  // ==========================================
  // RENDER RANDOM FOREST PREDICTIONS
  // ==========================================

  function renderPredictions(predictions) {

    // Remove previous date's prediction results.
    layers.heatmap.clearLayers();
    layers.predictions.clearLayers();

    (predictions || []).forEach((item) => {

      const latitude = Number(item.latitude);
      const longitude = Number(item.longitude);

      if (
        !Number.isFinite(latitude) ||
        !Number.isFinite(longitude)
      ) {
        return;
      }

      const color = riskColor(item.risk_level);

      const probability = Number(item.probability);

      const probabilityText = Number.isFinite(probability)
        ? `${(probability * 100).toFixed(2)}%`
        : "Not available";

      const predictionDate =
        item.expected_date || item.prediction_date || "Not available";


      // Risk heatmap circle.
      const circle = L.circle(
        [latitude, longitude],
        {
          radius:
            item.risk_level === "High" ? 38000 :
            item.risk_level === "Medium" ? 28000 : 18000,

          color: color,
          fillColor: color,
          fillOpacity: 0.25,
          weight: 1,
        }
      );

      circle.bindPopup(`
        <div>
          <strong>${item.location}</strong><br>
          Predicted Risk:
          <strong style="color:${color}">
            ${item.risk_level}
          </strong><br>
          Probability: ${probabilityText}<br>
          Prediction Date: ${predictionDate}<br>
          <small>Model: Random Forest</small>
        </div>
      `);

      circle.on("click", () => {
        if (typeof options.onSelect === "function") {
          options.onSelect(item);
        }
      });

      circle.addTo(layers.heatmap);


      // District prediction marker.
      const marker = L.marker(
        [latitude, longitude],
        {
          icon: markerIcon(color),
        }
      );

      marker.bindPopup(`
        <div>
          <strong>${item.location}</strong><br>
          Risk:
          <strong style="color:${color}">
            ${item.risk_level}
          </strong><br>
          Probability: ${probabilityText}<br>
          Prediction Date: ${predictionDate}<br>
          <small>Source: Random Forest</small>
        </div>
      `);

      marker.on("click", () => {
        if (typeof options.onSelect === "function") {
          options.onSelect(item);
        }
      });

      marker.addTo(layers.predictions);

    });

  }


  // ==========================================
  // NGO AND SHELTER LOCATIONS
  // ==========================================

  (options.places || []).forEach((place) => {

    if (
      !Number.isFinite(Number(place.latitude)) ||
      !Number.isFinite(Number(place.longitude))
    ) {
      return;
    }

    const isNgo = place.type === "ngo";

    const marker = L.marker(
      [
        Number(place.latitude),
        Number(place.longitude)
      ],
      {
        icon: markerIcon(
          isNgo ? "#7C3AED" : "#2563EB"
        ),
      }
    );

    const popup = document.createElement("div");

    const title = document.createElement("strong");

    title.textContent = place.name || "Location";

    popup.appendChild(title);
    popup.appendChild(document.createElement("br"));

    popup.appendChild(
      document.createTextNode(
        `${isNgo ? "NGO" : "Shelter"} · ${place.state || ""}`
      )
    );

    marker.bindPopup(popup);

    marker.addTo(
      isNgo ? layers.ngos : layers.shelters
    );

  });


  // ==========================================
  // INITIAL MAP LAYERS
  // ==========================================

  renderPredictions(options.predictions || []);

  if (options.showHeatmap !== false) {
    layers.heatmap.addTo(map);
  }

  layers.predictions.addTo(map);

  if (options.showNgos !== false) {
    layers.ngos.addTo(map);
  }

  if (options.showShelters) {
    layers.shelters.addTo(map);
  }


  // ==========================================
  // UPDATE PREDICTIONS WHEN DATE CHANGES
  // ==========================================

  function updatePredictions(newPredictions) {

    renderPredictions(newPredictions);

  }


  setTimeout(() => {
    map.invalidateSize();
  }, 200);


  if (options.marker) {

    L.marker(options.marker, {
      icon: markerIcon("#DC2626"),
    }).addTo(map);

  }


  if (typeof options.onClick === "function") {

    map.on("click", (event) => {

      options.onClick(
        event.latlng.lat,
        event.latlng.lng
      );

    });

  }


  return {
    map,
    layers,
    updatePredictions,
  };

}

window.createResqMap = createResqMap;
