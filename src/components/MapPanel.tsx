import L from 'leaflet'
import { Circle, MapContainer, Marker, Popup, TileLayer, useMapEvents, ZoomControl } from 'react-leaflet'
import { malaysiaCenter, places } from '../data/mockData'
import { riskColor } from '../services/predictionService'
import type { MapLayers, PredictionResult } from '../types'

const ngoIcon = L.divIcon({
  className: '',
  html: '<div class="resq-marker" style="width:18px;height:18px;background:#7C3AED">●</div>',
  iconSize: [18, 18],
  iconAnchor: [9, 9],
})

const shelterIcon = L.divIcon({
  className: '',
  html: '<div class="resq-marker" style="width:18px;height:18px;background:#2563EB">●</div>',
  iconSize: [18, 18],
  iconAnchor: [9, 9],
})

const pinIcon = L.divIcon({
  className: '',
  html: '<div style="width:18px;height:18px;border-radius:999px;background:#DC2626;border:3px solid white;box-shadow:0 2px 8px rgba(0,0,0,.3)"></div>',
  iconSize: [18, 18],
  iconAnchor: [9, 9],
})

function ClickCapture({ onClick }: { onClick?: (lat: number, lng: number) => void }) {
  useMapEvents({
    click(event) {
      onClick?.(event.latlng.lat, event.latlng.lng)
    },
  })
  return null
}

export function MapPanel({
  predictions,
  layers,
  onSelect,
  selectedId,
  marker,
  onMapClick,
  zoom = 6.4,
  className = '',
}: {
  predictions: PredictionResult[]
  layers: MapLayers
  onSelect?: (prediction: PredictionResult) => void
  selectedId?: string
  marker?: [number, number]
  onMapClick?: (lat: number, lng: number) => void
  zoom?: number
  className?: string
}) {
  return (
    <div className={`overflow-hidden rounded-xl ${className}`}>
      <MapContainer
        center={malaysiaCenter}
        zoom={zoom}
        zoomControl={false}
        scrollWheelZoom
        className="h-full w-full"
        attributionControl={false}
      >
        <TileLayer url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png" />
        <ZoomControl position="topright" />
        <ClickCapture onClick={onMapClick} />

        {layers.heatmap
          ? predictions.map((prediction) => (
              <Circle
                key={prediction.id}
                center={[prediction.latitude, prediction.longitude]}
                radius={prediction.riskLevel === 'High' ? 38000 : prediction.riskLevel === 'Medium' ? 28000 : 18000}
                pathOptions={{
                  color: riskColor(prediction.riskLevel),
                  fillColor: riskColor(prediction.riskLevel),
                  fillOpacity: prediction.id === selectedId ? 0.42 : 0.28,
                  weight: 0,
                }}
                eventHandlers={{
                  click: () => onSelect?.(prediction),
                }}
              />
            ))
          : null}

        {layers.ngos
          ? places
              .filter((place) => place.type === 'ngo')
              .map((place) => (
                <Marker key={place.id} position={[place.latitude, place.longitude]} icon={ngoIcon}>
                  <Popup>
                    <strong>{place.name}</strong>
                    <br />
                    NGO · {place.state}
                  </Popup>
                </Marker>
              ))
          : null}

        {layers.shelters
          ? places
              .filter((place) => place.type === 'shelter')
              .map((place) => (
                <Marker key={place.id} position={[place.latitude, place.longitude]} icon={shelterIcon}>
                  <Popup>
                    <strong>{place.name}</strong>
                    <br />
                    Shelter · {place.state}
                  </Popup>
                </Marker>
              ))
          : null}

        {marker ? (
          <Marker position={marker} icon={pinIcon}>
            <Popup>Selected location</Popup>
          </Marker>
        ) : null}
      </MapContainer>
    </div>
  )
}
