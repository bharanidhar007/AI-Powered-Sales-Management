import Link from 'next/link'
import axios from 'axios'
import {useEffect, useState} from 'react'

export default function Home(){
  const [leads, setLeads] = useState([])
  useEffect(()=>{
    async function load(){
      try {
        const res = await axios.get((process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000') + '/api/leads')
        setLeads(res.data)
      } catch(err){
        console.error(err)
      }
    }
    load()
  },[])
  return <div style={{padding:20}}>
    <h1>AI Sales Assistant — Leads</h1>
    <Link href="/leads/new"><button>Create new lead</button></Link>
    <ul>
      {leads.map(l=> <li key={l.id}><Link href={`/leads/${l.id}`}>{l.name} — {l.email} {l.crm_provider ? `(synced:${l.crm_provider})` : ''}</Link></li>)}
    </ul>
  </div>
}
