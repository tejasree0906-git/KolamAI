const fs=require("fs"),vm=require("vm"),assert=require("assert")
const dir="validation/"
let rows=["route,image,points,strands,player_controls,canvas_commands"]
for(const file of fs.readdirSync(dir).filter(n=>n.endsWith(".html")).sort()){
 const html=fs.readFileSync(dir+file,"utf8")
 const src=html.split("<script>")[1].split("</script>")[0]
 let lines=[],arcs=[],path,cb
 const ctx={save(){},restore(){},scale(){},translate(){},fillRect(){lines=[];arcs=[]},createRadialGradient:()=>({addColorStop(){}}),beginPath(){path=[]},moveTo(x,y){path.push([x,y])},lineTo(x,y){path.push([x,y])},arc(x,y){arcs.push([x,y])},fill(){},stroke(){lines.push(path)}}
 const nodes={},q=k=>nodes[k]??={clientWidth:960,clientHeight:422,value:1,getContext:()=>ctx,setAttribute(){}}
 const env=vm.createContext({document:{querySelector:q},ResizeObserver:class{observe(){}},devicePixelRatio:1,performance:{now:()=>0},cancelAnimationFrame(){},requestAnimationFrame:f=>{cb=f;return 1}})
 vm.runInContext(src,env)
 const data=JSON.parse(vm.runInContext('JSON.stringify(data)',env))
 const total=data.strands.reduce((n,s)=>n+s.length,0)
 assert.equal(q('#seek').max,total)
 q('#guide').onclick({currentTarget:q('#guide')})
 assert.equal(lines.length,0)
 q('#next').onclick(); assert(q('#seek').value>0)
 q('#back').onclick(); assert.equal(q('#seek').value,0)
 q('#play').onclick();cb(80);let first=q('#seek').value;assert(first>0)
 q('#play').onclick();cb(160);assert.equal(q('#seek').value,first)
 q('#rate').value=2;q('#rate').oninput();q('#reset').onclick();cb(80)
 assert.equal(q('#seek').value,2*first)
 q('#seek').value=total;q('#seek').oninput()
 assert.equal(q('output').textContent,'100%')
 assert.deepStrictEqual(lines,data.strands)
 assert.deepStrictEqual(arcs.slice(0,-2),data.dots.map(d=>d.slice(0,2)))
 q('canvas').clientWidth=320;vm.runInContext('paint()',env)
 assert.deepStrictEqual(lines,data.strands)
 const drawnStrands=lines.length; q('#reset').onclick();assert.equal(q('#seek').value,0)
 rows.push([file.slice(0,-8),file.slice(-8,-5),total,drawnStrands,'PASS','PASS'].join(','))
}
fs.writeFileSync(dir+'playback.csv',rows.join('\n')+'\n')
console.log(rows.length-1,'player scripts passed')
