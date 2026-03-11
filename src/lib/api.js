export async function askAgent(query){

  const res = await fetch("/api/agent",{
    method:"POST",
    headers:{
      "Content-Type":"application/json"
    },
    body:JSON.stringify({query})
  })

  return res.json()
}