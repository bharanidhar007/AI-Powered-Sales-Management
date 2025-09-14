import {useState,useEffect} from 'react'
import axios from 'axios'
import {useRouter} from 'next/router'

export default function LeadDetail(){
  const router = useRouter()
  const {id} = router.query
  const [lead, setLead] = useState(null)
  const [name,setName]=useState('')
  const [email,setEmail]=useState('')

  useEffect(()=>{
    if(!id) return
    async function load(){
      const res = await axios.get((process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000') + '/api/leads/' + id)
      setLead(res.data)
      setName(res.data.name)
      setEmail(res.data.email)
    }
    load()
  },[id])

  const save = async ()=>{
    await axios.put((process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000') + '/api/leads/' + id, {name,email})
    const res = await axios.get((process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000') + '/api/leads/' + id)
    setLead(res.data)
    alert('Saved')
  }

  const remove = async ()=>{
    if(!confirm('Delete lead?')) return
    await axios.delete((process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000') + '/api/leads/' + id)
    router.push('/')
  }

  const sync = async ()=>{
    try{
      const res = await axios.post((process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000') + '/api/hubspot/sync/' + id)
      alert('Sync result: ' + JSON.stringify(res.data))
      const r2 = await axios.get((process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000') + '/api/leads/' + id)
      setLead(r2.data)
    }catch(e){
      alert('Error syncing. Make sure HubSpot is connected via /api/hubspot/auth and a token exists. See backend logs.')
      console.error(e)
    }
  }

  if(!lead) return <div>Loading...</div>
  return <div style={{padding:20}}>
    <h2>Lead {lead.id}</h2>
    <div>
      <input value={name} onChange={e=>setName(e.target.value)} />
    </div>
    <div>
      <input value={email} onChange={e=>setEmail(e.target.value)} />
    </div>
    <div>
      <button onClick={save}>Save</button>
      <button onClick={remove}>Delete</button>
      <button onClick={sync}>Sync to HubSpot</button>
    </div>
    <pre>{JSON.stringify(lead.metadata, null, 2)}</pre>
  </div>
}
