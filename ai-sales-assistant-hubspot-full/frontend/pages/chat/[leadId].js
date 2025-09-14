import {useState, useEffect} from 'react'
import axios from 'axios'
import {useRouter} from 'next/router'

export default function ChatPage(){
  const router = useRouter()
  const {leadId} = router.query
  const [messages,setMessages]=useState([])
  const [txt,setTxt]=useState("")

  useEffect(()=>{},[leadId])

  const send = async ()=>{
    if(!txt) return
    try {
      const res = await axios.post((process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000') + '/api/chat', {lead_id: parseInt(leadId), message: txt})
      setMessages(prev => [...prev, {role:'user', text:txt}, {role:'assistant', text:res.data.reply}])
      setTxt("")
    } catch(err){
      console.error(err)
      alert('Error sending message (check backend and CORS)')
    }
  }

  return <div style={{padding:20}}>
    <h2>Chat — Lead {leadId}</h2>
    <div style={{border:'1px solid #ddd',height:400,overflow:'auto',padding:10}}>
      {messages.map((m,i)=><div key={i}><b>{m.role}:</b> {m.text}</div>)}
    </div>
    <textarea value={txt} onChange={e=>setTxt(e.target.value)} style={{width:'100%',height:80}} />
    <button onClick={send}>Send</button>
  </div>
}
