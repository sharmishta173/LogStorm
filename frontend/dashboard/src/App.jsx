import { useEffect, useState } from "react"

export default function App() {

  const [logs, setLogs] = useState([])
  const [alerts, setAlerts] = useState([])

  useEffect(() => {

    // FETCH ALERTS
    const fetchAlerts = async () => {

      try {

        const response = await fetch(
          "http://127.0.0.1:8001/alerts"
        )

        const data = await response.json()

        console.log("ALERT DATA")
        console.log(data)

        setAlerts(data.data)

      } catch (error) {

        console.log(error)
      }
    }

    // INITIAL FETCH
    fetchAlerts()

    // REFRESH EVERY 2 SECONDS
    const alertInterval = setInterval(
      fetchAlerts,
      2000
    )

    // LOG WEBSOCKET
    const logSocket = new WebSocket(
      "ws://127.0.0.1:8001/ws/logs"
    )

    logSocket.onmessage = (event) => {

      const data = JSON.parse(event.data)

      setLogs(data)
    }

    return () => {

      clearInterval(alertInterval)

      logSocket.close()
    }

  }, [])

  return (

    <div className="min-h-screen bg-black text-white p-10">

      <h1 className="text-5xl font-bold text-red-500 mb-10">
        LogStorm AI Ops Dashboard
      </h1>

      {/* ALERTS */}

      <h2 className="text-3xl text-yellow-400 mb-5">
        Active Alerts
      </h2>

      <div className="space-y-4 mb-10">

        {
          alerts.length === 0 ? (

            <div className="text-gray-400">
              No active alerts
            </div>

          ) : (

            alerts.map((alert, index) => (

              <div
                key={index}
                className="bg-red-900 border border-red-500 p-5 rounded-lg"
              >

                <div className="text-xl font-bold text-red-300">
                  {alert.service}
                </div>

                <div className="mt-2">
                  {alert.message}
                </div>

                <div className="text-sm text-gray-300 mt-2">
                  {alert.timestamp}
                </div>

              </div>
            ))
          )
        }

      </div>

      {/* LIVE LOGS */}

      <h2 className="text-3xl mb-5">
        Live Logs
      </h2>

      <div className="space-y-4">

        {
          logs.map((log, index) => (

            <div
              key={index}
              className="border border-gray-700 p-5 rounded-lg bg-gray-900"
            >

              <div className="text-red-400 font-bold">
                {log.level}
              </div>

              <div className="text-xl">
                {log.service}
              </div>

              <div>
                {log.message}
              </div>

              <div className="text-sm text-gray-400 mt-2">
                {log.timestamp}
              </div>

            </div>
          ))
        }

      </div>

    </div>
  )
}