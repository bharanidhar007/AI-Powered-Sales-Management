import { useState } from 'react';
import axios from 'axios';

const industries = ['real_estate','solar','car_sales'];
const personalities = ['friendly','busy','rude','skeptical'];

export default function Practice(){
  const [industry, setIndustry] = useState(industries[0]);
  const [persona, setPersona] = useState(personalities[0]);
  const [session, setSession] = useState(null);
  const [initialObjection, setInitialObjection] = useState('');

  async function startSession(){
    try{
      const res = await axios.post('/api/session/create', { industry, personality: persona });
      setSession(res.data.sessionId);
      setInitialObjection(res.data.initialObjection || '');
      // In a complete app: fetch agora token and join voice channel here
    }catch(e){
      alert('Error creating session: ' + (e?.response?.data?.detail || e.message));
    }
  }

  return (
    <div style={{padding: 24, fontFamily:'Arial', maxWidth: 720, margin:'auto'}}>
      <h2>Practice objections</h2>
      <div style={{marginTop:12}}>
        <label>Industry</label>
        <select value={industry} onChange={e=>setIndustry(e.target.value)} style={{display:'block',padding:8,marginTop:6}}>
          {industries.map(i=> <option key={i} value={i}>{i}</option>)}
        </select>
      </div>

      <div style={{marginTop:12}}>
        <label>Personality</label>
        <select value={persona} onChange={e=>setPersona(e.target.value)} style={{display:'block',padding:8,marginTop:6}}>
          {personalities.map(p=> <option key={p} value={p}>{p}</option>)}
        </select>
      </div>

      <button onClick={startSession} style={{marginTop:16,padding:'10px 16px'}}>Start Practice (Voice)</button>

      {session && (
        <div style={{marginTop:20}}>
          <strong>Session:</strong> {session}
          <div style={{marginTop:12}}>
            <strong>Initial objection:</strong>
            <div style={{marginTop:8, padding:12, background:'#f3f3f3'}}>{initialObjection}</div>
          </div>
        </div>
      )}
    </div>
  )
}
