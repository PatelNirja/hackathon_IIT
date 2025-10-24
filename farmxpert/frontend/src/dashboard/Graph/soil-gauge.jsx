import { useMemo } from "react"

export default function SoilGauge({ value, type }) {
  const { color, label, unit, min, max } = useMemo(() => {
    switch (type) {
      case "moisture":
        return {
          color: value < 40 ? "#f59e0b" : value > 80 ? "#ef4444" : "#22c55e",
          label: "Moisture",
          unit: "%",
          min: 0,
          max: 100,
        }
      case "temperature":
        return {
          color: value < 30 ? "#3b82f6" : value > 70 ? "#ef4444" : "#22c55e",
          label: "Temperature",
          unit: "°C",
          min: 0,
          max: 100,
        }
      case "ph":
        return {
          color: value < 30 ? "#ef4444" : value > 80 ? "#f59e0b" : "#22c55e",
          label: "pH",
          unit: "",
          min: 0,
          max: 100,
        }
      default:
        return {
          color: "#22c55e",
          label: "Value",
          unit: "",
          min: 0,
          max: 100,
        }
    }
  }, [value, type])

  const circumference = 2 * Math.PI * 45
  const strokeDasharray = circumference
  const strokeDashoffset = circumference - (value / 100) * circumference

  return (
    <div style={{ display: "flex", justifyContent: "center", marginTop: "1rem" }}>
      <div style={{ position: "relative", width: "120px", height: "120px" }}>
        <svg width="120" height="120" style={{ transform: "rotate(-90deg)" }}>
          {/* Background circle */}
          <circle cx="60" cy="60" r="45" stroke="#454545" strokeWidth="8" fill="transparent" />
          {/* Progress circle */}
          <circle
            cx="60"
            cy="60"
            r="45"
            stroke={color}
            strokeWidth="8"
            fill="transparent"
            strokeDasharray={strokeDasharray}
            strokeDashoffset={strokeDashoffset}
            strokeLinecap="round"
            style={{
              transition: "stroke-dashoffset 0.5s ease-in-out",
            }}
          />
        </svg>
        <div
          style={{
            position: "absolute",
            top: "50%",
            left: "50%",
            transform: "translate(-50%, -50%)",
            textAlign: "center",
          }}
        >
          <div style={{ fontSize: "1.25rem", fontWeight: "bold", color: color }}>
            {value.toFixed(0)}
            {unit}
          </div>
        </div>
      </div>
    </div>
  )
}