// Test-only transaction simulator. Never used by the deployed app.
(() => {
 const databases=window.__dbs??=new Map();
 const makeReq=()=>({result:undefined,error:null,onsuccess:null,onerror:null});
 const copy=x=>structuredClone(x);
 const cmp=(a,b)=>Array.isArray(a)&&Array.isArray(b)?(a.reduce((v,x,i)=>v||(i<b.length?cmp(x,b[i]):1),0)||a.length-b.length):Array.isArray(a)?1:Array.isArray(b)?-1:a<b?-1:a>b?1:0;
 const range=(lo,hi,loOpen,hiOpen)=>({includes:k=>(lo===undefined||cmp(k,lo)>0||!loOpen&&cmp(k,lo)===0)&&(hi===undefined||cmp(k,hi)<0||!hiOpen&&cmp(k,hi)===0)});
 Object.defineProperty(window,'IDBKeyRange',{configurable:true,value:{bound:range,lowerBound:(k,o)=>range(k,undefined,o,false)}});
 const path=(v,k)=>Array.isArray(k)?k.map(x=>path(v,x)):k.split('.').reduce((o,p)=>o?.[p],v);
 const keys={sortKey:'sortKey',categorySort:['value.category_id','sortKey'],tokens:'tokens'};
 class DB {
  constructor(name){this.name=name;this.version=0;this.tables=new Map();this.objectStoreNames={contains:n=>this.tables.has(n)}}
  createObjectStore(n){this.tables.set(n,new Map());return {createIndex(){}}}
  close(){}
  transaction(names,mode,upgrade=false){const db=this;let pending=0,done=false,started=false,timer,local=upgrade?db.tables:new Map(names.map(n=>[n,copy(db.tables.get(n))]));
   const tx={error:null,oncomplete:null,onabort:null,onerror:null,abort(){if(done)return;done=true;clearTimeout(timer);setTimeout(()=>tx.onabort?.(),0)},objectStore(n){const m=local.get(n);return {indexNames:{contains:()=>false},createIndex(){},index(i){return {getAllKeys:r=>req(()=>{let arr=[];for(let [id,v] of m){let k=path(v,keys[i]);for(let key of i==='tokens'&&Array.isArray(k)?k:[k])if(key!==undefined&&(!r||r.includes(key)))arr.push([key,id])}arr.sort((a,b)=>cmp(a[0],b[0])||cmp(a[1],b[1]));return arr.map(z=>z[1])})}},openCursor(){const ks=[...m.keys()],r=makeReq();let i=0;function step(){pending++;queueMicrotask(()=>{if(done)return;try{let k=ks[i];r.result=i>=ks.length?null:{value:copy(m.get(k)),update:v=>m.set(k,copy(v)),continue(){i++;step()}};r.onsuccess?.()}catch(e){tx.error=e;tx.abort()}finally{pending--;finish()}})}step();return r},get:k=>req(()=>copy(m.get(k))),getAll:()=>req(()=>[...m.values()].map(copy)),put:v=>req(()=>{if(window.__failIDB){tx.error=new DOMException('test quota','QuotaExceededError');tx.abort();return}m.set(v.key,copy(v));return v.key}),delete:k=>req(()=>m.delete(k))}}};
   function finish(){clearTimeout(timer);if(done||pending)return;timer=setTimeout(()=>{if(done||pending)return;done=true;if(mode==='readwrite'&&!upgrade)for(const [n,m] of local)db.tables.set(n,m);tx.oncomplete?.()},0)}
   function req(f){const r=makeReq();pending++;setTimeout(()=>{if(done)return;try{r.result=f();if(!done)r.onsuccess?.()}catch(e){tx.error=e;r.error=e;r.onerror?.();tx.abort()}finally{pending--;finish()}},0);return r}
   finish();return tx
  }
 }
 Object.defineProperty(window,'indexedDB',{configurable:true,value:{deleteDatabase(n){let r=makeReq();setTimeout(()=>{databases.delete(n);r.onsuccess?.()},0);return r},open(n,v){let r=makeReq();setTimeout(()=>{let d=databases.get(n);if(!d){d=new DB(n);databases.set(n,d)}r.result=d;if(d.version<v){let tx=d.transaction([],'versionchange',true);r.transaction=tx;tx.oncomplete=()=>{d.version=v;r.onsuccess?.()};tx.onabort=()=>{r.error=tx.error;r.onerror?.()};r.onupgradeneeded?.({oldVersion:d.version,newVersion:v})}else r.onsuccess?.()},0);return r}}});
 if(window.__restoreDB){for(const [name,rows] of window.__restoreDB){let d=new DB(name);d.version=1;d.tables=new Map(rows.map(([k,v])=>[k,new Map(v)]));databases.set(name,d)}}
 const legacy=window.__legacy??={};Object.defineProperty(window,'localStorage',{configurable:true,value:{getItem:k=>legacy[k]??null,setItem:(k,v)=>legacy[k]=String(v),removeItem:k=>delete legacy[k]}});
})();
