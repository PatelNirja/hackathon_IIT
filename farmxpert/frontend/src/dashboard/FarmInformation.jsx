"use client"

import { useState, useEffect, useRef } from "react"
import { motion } from "framer-motion"
import { useTheme } from "next-themes"
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs"
import { Button } from "@/components/ui/button"
import { Droplets, ThermometerSun, FlaskRoundIcon as Flask, Info, RefreshCw, Calendar, Sprout } from "lucide-react"
import MoistureSVGChart from "./Graph/moisture"
import TemperatureSVGChart from "./Graph/tempature"
import PhSVGChart from "./Graph/ph"
import SoilGauge from "./Graph/soil-gauge"
import "../../../styles/components.css"
import "../../../styles/pages.css"
import "../../../styles/pages-dark-farmer.css"
import dynamic from "next/dynamic"

// Simulated soil data
const initialSoilData = {
  moisture: 65, // percentage
  temperature: 22, // celsius
  ph: 6.5, // pH scale
  lastUpdated: new Date().toISOString(),
}

// Responsive chart container component
function ResponsiveChartContainer({ selectedChart }) {
  const [dimensions, setDimensions] = useState({ width: 0, height: 0 })
  const containerRef = useRef(null)

  useEffect(() => {
    function updateSize() {
      if (containerRef.current) {
        const width = containerRef.current.clientWidth
        const height = 300 // fixed height or could be dynamic
        setDimensions({ width, height })
      }
    }
    updateSize()
    window.addEventListener("resize", updateSize)
    return () => window.removeEventListener("resize", updateSize)
  }, [])

  return (
    <div ref={containerRef} style={{ width: "100%", height: dimensions.height }}>
      {selectedChart === "moisture" && <MoistureSVGChart width={dimensions.width} height={dimensions.height} />}
      {selectedChart === "temperature" && <TemperatureSVGChart width={dimensions.width} height={dimensions.height} />}
      {selectedChart === "ph" && <PhSVGChart width={dimensions.width} height={dimensions.height} />}
    </div>
  )
}

export default function FarmerDashboard() {
  const { theme } = useTheme()
  const [soilData, setSoilData] = useState(initialSoilData)
  const [isLoading, setIsLoading] = useState(false)
  const [selectedChart, setSelectedChart] = useState("moisture")

  // Dynamically import ModelViewer to avoid SSR issues
  const ModelViewer = dynamic(() => import("../../../components/ModelViewer"), { ssr: false })

  // Simulate fetching updated data
  const refreshData = async () => {
    setIsLoading(true)

    // Simulate API call
    await new Promise((resolve) => setTimeout(resolve, 1500))

    // Generate slightly different values
    setSoilData({
      moisture: Math.max(30, Math.min(90, soilData.moisture + (Math.random() - 0.5) * 10)),
      temperature: Math.max(15, Math.min(30, soilData.temperature + (Math.random() - 0.5) * 3)),
      ph: Math.max(5, Math.min(8, soilData.ph + (Math.random() - 0.5) * 0.5)),
      lastUpdated: new Date().toISOString(),
    })

    setIsLoading(false)
  }

  // Get suggestions based on soil data
  const getSuggestions = () => {
    const suggestions = []

    // Moisture suggestions
    if (soilData.moisture < 40) {
      suggestions.push({
        type: "warning",
        title: "Low Soil Moisture",
        description: "Your soil is too dry. Consider watering your crops soon.",
        icon: Droplets,
      })
    } else if (soilData.moisture > 80) {
      suggestions.push({
        type: "warning",
        title: "High Soil Moisture",
        description: "Your soil is too wet. Avoid watering until moisture levels decrease.",
        icon: Droplets,
      })
    }

    // Temperature suggestions
    if (soilData.temperature < 18) {
      suggestions.push({
        type: "warning",
        title: "Low Soil Temperature",
        description: "Soil temperature is low. Consider using mulch to increase soil temperature.",
        icon: ThermometerSun,
      })
    } else if (soilData.temperature > 28) {
      suggestions.push({
        type: "warning",
        title: "High Soil Temperature",
        description: "Soil temperature is high. Consider providing shade or irrigation.",
        icon: ThermometerSun,
      })
    }

    // pH suggestions
    if (soilData.ph < 5.5) {
      suggestions.push({
        type: "warning",
        title: "Low Soil pH",
        description: "Your soil is too acidic. Consider adding lime to raise pH.",
        icon: Flask,
      })
    } else if (soilData.ph > 7.5) {
      suggestions.push({
        type: "warning",
        title: "High Soil pH",
        description: "Your soil is too alkaline. Consider adding sulfur to lower pH.",
        icon: Flask,
      })
    }

    // If everything is good, add a positive suggestion
    if (suggestions.length === 0) {
      suggestions.push({
        type: "info",
        title: "Optimal Soil Conditions",
        description: "Your soil conditions are currently optimal for most crops.",
        icon: Info,
      })
    }

    // Add general suggestions
    suggestions.push({
      type: "info",
      title: "Scheduled Maintenance",
      description: "Remember to check your irrigation system weekly.",
      icon: Calendar,
    })

    suggestions.push({
      type: "info",
      title: "Crop Rotation",
      description: "Consider rotating crops next season to maintain soil health.",
      icon: Sprout,
    })

    return suggestions
  }

  // Format date for display
  const formatDate = (dateString) => {
    const date = new Date(dateString)
    return date.toLocaleString()
  }

  const [clientLastUpdated, setClientLastUpdated] = useState("")

  useEffect(() => {
    setClientLastUpdated(formatDate(soilData.lastUpdated))
  }, [soilData.lastUpdated])

  // Get status color based on value
  const getStatusColor = (value, type) => {
    if (type === "moisture") {
      if (value < 40 || value > 80) return "status-warning"
      return "status-optimal"
    } else if (type === "temperature") {
      if (value < 18 || value > 28) return "status-warning"
      return "status-optimal"
    } else if (type === "ph") {
      if (value < 5.5 || value > 7.5) return "status-warning"
      return "status-optimal"
    }
    return "status-optimal"
  }

  // Simulate initial data load
  useEffect(() => {
    refreshData()
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [])

  const suggestions = getSuggestions()

  const isDark = theme === "dark"

  return (
    <>
    <div
      className={`dashboard-container ${isDark ? "dark" : ""}`}
      style={{ position: "relative" }}
    >
      <div
        style={{
          position: "absolute",
          top: 0,
          left: 0,
          width: "100%",
          height: "100%",
          zIndex: 0,
        }}
      >
        <ModelViewer modelPath="/bamboo_bush_fbx.glb" />
      </div>
      <div className="container">
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.5 }}
          style={{ display: "flex", flexDirection: "column", gap: "2rem" }}
        >
          <div style={{ display: "flex", flexDirection: "column", gap: "1rem" }}>
            <div className="dashboard-header">
              <h1 className="dashboard-title">Farmer Dashboard</h1>
              <p className="dashboard-subtitle">Monitor your soil conditions and get personalized recommendations.</p>
            </div>
            <div style={{ display: "flex", justifyContent: "flex-end" }}>
              <Button onClick={refreshData} disabled={isLoading} className="btn btn-primary">
                <RefreshCw
                  className={isLoading ? "animate-rotate" : ""}
                  style={{ marginRight: "8px", width: "16px", height: "16px" }} />
                {isLoading ? "Refreshing..." : "Refresh Data"}
              </Button>
            </div>
          </div>

          <div className="stats-grid">
            <motion.div
              initial={{ opacity: 0, scale: 0.9 }}
              animate={{ opacity: 1, scale: 1 }}
              transition={{ duration: 0.5, delay: 0.1 }}
            >
              <div className="stat-card">
                <div className="stat-header">
                  <div className="stat-title">Soil Moisture</div>
                  <Droplets className="stat-icon" />
                </div>
                <div style={{ display: "flex", alignItems: "center", gap: "1rem" }}>
                  <div>
                    <div className="stat-value">{soilData.moisture.toFixed(1)}%</div>
                    <div className={`stat-status ${getStatusColor(soilData.moisture, "moisture")}`}>
                      {soilData.moisture < 40 ? "Low" : soilData.moisture > 80 ? "High" : "Optimal"}
                    </div>
                  </div>
                  <SoilGauge value={soilData.moisture} type="moisture" />
                </div>
              </div>
            </motion.div>

            <motion.div
              initial={{ opacity: 0, scale: 0.9 }}
              animate={{ opacity: 1, scale: 1 }}
              transition={{ duration: 0.5, delay: 0.2 }}
            >
              <div className="stat-card">
                <div className="stat-header">
                  <div className="stat-title">Soil Temperature</div>
                  <ThermometerSun className="stat-icon" />
                </div>
                <div style={{ display: "flex", alignItems: "center", gap: "1rem" }}>
                  <div>
                    <div className="stat-value">{soilData.temperature.toFixed(1)}°C</div>
                    <div className={`stat-status ${getStatusColor(soilData.temperature, "temperature")}`}>
                      {soilData.temperature < 18 ? "Low" : soilData.temperature > 28 ? "High" : "Optimal"}
                    </div>
                  </div>
                  <SoilGauge value={((soilData.temperature - 10) / 30) * 100} type="temperature" />
                </div>
              </div>
            </motion.div>

            <motion.div
              initial={{ opacity: 0, scale: 0.9 }}
              animate={{ opacity: 1, scale: 1 }}
              transition={{ duration: 0.5, delay: 0.3 }}
            >
              <div className="stat-card">
                <div className="stat-header">
                  <div className="stat-title">Soil pH</div>
                  <Flask className="stat-icon" />
                </div>
                <div style={{ display: "flex", alignItems: "center", gap: "1rem" }}>
                  <div>
                    <div className="stat-value">{soilData.ph.toFixed(1)}</div>
                    <div className={`stat-status ${getStatusColor(soilData.ph, "ph")}`}>
                      {soilData.ph < 5.5 ? "Acidic" : soilData.ph > 7.5 ? "Alkaline" : "Optimal"}
                    </div>
                  </div>
                  <SoilGauge value={((soilData.ph - 4) / 6) * 100} type="ph" />
                </div>
              </div>
            </motion.div>
          </div>

          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.5, delay: 0.4 }}
          >
            <div className="chart-container">
              <div className="chart-header">
                <div className="chart-title">Soil Data History</div>
                <div className="chart-description">Last updated: {clientLastUpdated}</div>
              </div>
              <div className="chart-buttons">
                <button
                  className={`chart-button ${selectedChart === "moisture" ? "active" : ""}`}
                  onClick={() => setSelectedChart("moisture")}
                >
                  Moisture Graph
                </button>
                <button
                  className={`chart-button ${selectedChart === "temperature" ? "active" : ""}`}
                  onClick={() => setSelectedChart("temperature")}
                >
                  Temperature Graph
                </button>
                <button
                  className={`chart-button ${selectedChart === "ph" ? "active" : ""}`}
                  onClick={() => setSelectedChart("ph")}
                >
                  pH Graph
                </button>
              </div>
              <ResponsiveChartContainer selectedChart={selectedChart} />
            </div>
          </motion.div>

          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.5, delay: 0.5 }}
          >
            <div className="chart-container">
              <div className="chart-header">
                <div className="chart-title">Recommendations & Alerts</div>
                <div className="chart-description">Based on your current soil conditions</div>
              </div>
              <div style={{ display: "flex", flexDirection: "column", gap: "1rem" }}>
                {suggestions.map((suggestion, index) => (
                  <motion.div
                    key={index}
                    initial={{ opacity: 0, x: -20 }}
                    animate={{ opacity: 1, x: 0 }}
                    transition={{ duration: 0.3, delay: 0.1 * index }}
                  >
                    <div className={`alert alert-${suggestion.type === "warning" ? "warning" : "info"}`}>
                      <suggestion.icon style={{ width: "16px", height: "16px" }} />
                      <div>
                        <div style={{ fontWeight: "600", marginBottom: "4px" }}>{suggestion.title}</div>
                        <div>{suggestion.description}</div>
                      </div>
                    </div>
                  </motion.div>
                ))}
              </div>
            </div>
          </motion.div>
        </motion.div>
      </div>
    </div></>
  )
}