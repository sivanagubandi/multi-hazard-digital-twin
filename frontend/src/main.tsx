import React,{useEffect,useRef,useState} from 'react';
import {createRoot} from 'react-dom/client';
import mapboxgl from 'mapbox-gl';
import 'mapbox-gl/dist/mapbox-gl.css';
import './style.css';
function App(){
 const map=useRef<HTMLDivElement>(null);
 const [mode,setMode]=useState('committee');
 const [result,setResult]=useState('');
 const [error,setError]=useState('');
 const [busy,setBusy]=useState(false);
 const token=import.meta.env.VITE_MAPBOX_ACCESS_TOKEN;
 useEffect(()=>{if(!token||!map.current)return;const m=new mapboxgl.Map({container:map.current,accessToken:token,style:'mapbox://styles/mapbox/dark-v11',center:[80.648,16.506],zoom:12,pitch:45});m.addControl(new mapboxgl.NavigationControl());return()=>{m.remove()}},[token]);
 async function simulate(path:string,body:unknown){setBusy(true);setError('');setResult('');try{const r=await fetch((import.meta.env.VITE_API_URL||'')+path,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)});if(!r.ok)throw Error('API request failed: '+r.status);setResult(JSON.stringify(await r.json(),null,2))}catch(e){setError(String(e))}finally{setBusy(false)}}
 return <><header><strong>URBAN DIGITAL TWIN</strong><span>Vijayawada · Research prototype</span><nav><button onClick={()=>setMode('committee')}>Committee</button><button onClick={()=>setMode('public')}>Public</button></nav></header><main><aside><h2>{mode==='committee'?'Scenario controls':'Public safety'}</h2><p>Simulations are not official warnings.</p>{mode==='committee'?<><button disabled={busy} onClick={()=>simulate('/simulate/plume',{x:100,y:0,emission:1,wind:3,sigma_y:20,sigma_z:10})}>Chemical plume demo</button><button disabled={busy} onClick={()=>simulate('/simulate/route',{edges:[['A','B',1,true],['A','C',2,false],['C','B',2,false]],source:'A',target:'B'})}>Road closure demo</button><button disabled={busy} onClick={()=>simulate('/simulate/drainage',{points:[{id:'a',lon:80.648,lat:16.506,elevation:20},{id:'b',lon:80.649,lat:16.506,elevation:10}]})}>Drainage demo</button></>:<><p>No verified incident feed connected.</p><a href="https://sachet.ndma.gov.in/">Official NDMA alerts</a><p>Emergency assistance: 112</p></>}</aside><section className="map" ref={map}>{!token&&<p>Configure a restricted Mapbox token to load the map.</p>}</section><aside><h2>Scenario output</h2>{busy&&<p>Calculating…</p>}{error&&<p role="alert">{error}</p>}<pre>{result||'No scenario selected'}</pre></aside></main></>
}
createRoot(document.getElementById('root')!).render(<App/>);
