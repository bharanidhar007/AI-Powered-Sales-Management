import {useState} from 'react'
import axios from 'axios'
import {useRouter} from 'next/router'

export default function NewLead(){
  const [name,setName]=useState('')
  const [email,setEmail]=useState('')
  const router = useRouter()

  const create = async ()=>{
    try{
      await axios.post((process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000') + '/api/leads', {name, email})
      router.push('/')
    }catch(e){
      alert('Error creating lead')
      console.error(e)
    }
  }

  return <div style={{padding:20}}>
    <h2>New Lead</h2>
    <div>
      <input placeholder="Name" value={name} onChange={e=>setName(e.target.value)} />
    </div>
    <div>
      <input placeholder="Email" value={email} onChange={e=>setEmail(e.target.value)} />
    </div>
    <button onClick={create}>Create</button>
  </div>
}
