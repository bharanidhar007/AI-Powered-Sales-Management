import Link from 'next/link';
export default function Home(){
  return (
    <div style={{padding: 40, fontFamily: 'Arial'}}>
      <h1>AI Sales Objection Trainer</h1>
      <p>A starter UI to practice handling sales objections with AI.</p>
      <Link href="/practice"><a>Start Practicing →</a></Link>
    </div>
  )
}
