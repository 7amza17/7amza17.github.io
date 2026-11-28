// Test-only transaction simulator. Never used by the deployed app.
(() => {
 const databases=window.__dbs??=new Map();
 const makeReq=()=>({result:undefined,error:null,onsuccess:null,onerror:null});
 const copy=x=>structuredClone(x);
 class DB {
  constructor(name){this.name=name;this.tables=new Map();this.objectStoreNames={contains:n=>this.tables.has(n)}}
  createObjectStore(n){this.tables.set(n,new Map());return {createIndex(){}}}
  close(){}
  transaction(names,mode){const db=this;let pending=0,done=false,started=false,timer,local=new Map(names.map(n=>[n,copy(db.tables.get(n))]));
   const tx={error:null,oncomplete:null,onabort:null,onerror:null,abort(){if(done)return;done=true;clearTimeout(timer);setTimeout(()=>tx.onabort?.(),0)},objectStore(n){const m=local.get(n);return {get:k=>req(()=>copy(m.get(k))),getAll:()=>req(()=>[...m.values()].map(copy)),put:v=>req(()=>{if(window.__failIDB){tx.error=new DOMException('test quota','QuotaExceededError');tx.abort();return}m.set(v.key,copy(v));return v.key}),delete:k=>req(()=>m.delete(k))}}};
   function finish(){clearTimeout(timer);if(done||pending)return;timer=setTimeout(()=>{if(done||pending)return;done=true;if(mode==='readwrite')for(const [n,m] of local)db.tables.set(n,m);tx.oncomplete?.()},0)}
   function req(f){const r=makeReq();pending++;setTimeout(()=>{if(done)return;try{r.result=f();if(!done)r.onsuccess?.()}catch(e){tx.error=e;r.error=e;r.onerror?.();tx.abort()}finally{pending--;finish()}},0);return r}
   finish();return tx
  }
 }
 Object.defineProperty(window,'indexedDB',{configurable:true,value:{deleteDatabase(n){let r=makeReq();setTimeout(()=>{databases.delete(n);r.onsuccess?.()},0);return r},open(n){let r=makeReq();setTimeout(()=>{let d=databases.get(n);if(!d){d=new DB(n);databases.set(n,d);r.result=d;r.onupgradeneeded?.()}r.result=d;r.onsuccess?.()},0);return r}}});
 if(window.__restoreDB){for(const [name,rows] of window.__restoreDB){let d=new DB(name);d.tables=new Map(rows.map(([k,v])=>[k,new Map(v)]));databases.set(name,d)}}
 const legacy=window.__legacy??={};Object.defineProperty(window,'localStorage',{configurable:true,value:{getItem:k=>legacy[k]??null,setItem:(k,v)=>legacy[k]=String(v),removeItem:k=>delete legacy[k]}});
})();
