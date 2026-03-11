"use client"

import { useState } from "react"
import { askAgent } from "../lib/api"

export default function AgentUI() {

  const [query,setQuery] = useState("")
  const [result,setResult] = useState(null)
  const [loading,setLoading] = useState(false)

  async function handleSearch(){

    setLoading(true)

    const data = await askAgent(query)

    setResult(data)

    setLoading(false)
  }

  return (

    <div style={{maxWidth:"700px",margin:"40px auto"}}>

      <h1>✨ AI UI Generator</h1>

      <input
        style={{
          width:"100%",
          padding:"12px",
          borderRadius:"8px",
          marginBottom:"10px"
        }}
        placeholder="Contoh: Temukan tombol login"
        value={query}
        onChange={(e)=>setQuery(e.target.value)}
      />

      <button
        onClick={handleSearch}
        style={{
          width:"100%",
          padding:"12px",
          background:"#2563eb",
          color:"white",
          borderRadius:"8px"
        }}
      >
        Generate UI
      </button>

      {loading && <p>AI sedang menganalisis UI...</p>}

      {result && (

        <pre style={{
          marginTop: "20px",
          background: "#000",
          color: "#00ff9d",
          padding: "20px",
          borderRadius: "10px",
          whiteSpace: "pre-wrap",
          wordBreak: "break-word",
          overflowWrap: "break-word",
          maxHeight: "400px",
          overflow: "auto"
        }}>
          {JSON.stringify(result,null,2)}
        </pre>

      )}

    </div>
  )
}